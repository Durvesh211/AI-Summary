from fastapi import FastAPI
from fpdf import FPDF
from starlette.responses import FileResponse
from transformers import pipeline
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import pdfplumber
from fastapi import UploadFile, File
import io
from fastapi import HTTPException

# App
app = FastAPI()
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")


class ExportRequest(BaseModel):
    text: str


class TextRequest(BaseModel):
    text: str
    summary_type: str = "short"


class TranslationRequest(BaseModel):
    text: str
    language: str


keyword_model = pipeline("text2text-generation",
                         model="google/flan-t5-base"
                         )

user_db = {"admin": "12345",
           "user": "qwerty"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


def split_text(text, chunk_size=500):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks


def get_length_params(summary_type):
    if summary_type == "long":
        return {"max_new_tokens": 300, "min_length": 120, "do_sample": False}
    else:
        return {"max_new_tokens": 120, "min_length": 50, "do_sample": False}


# HomePage
@app.get("/")
def home():
    return {
        "message": " Backend Working"
    }


# LOGIN
@app.post("/login")
def login(data: dict):
    username = data.get("username")
    password = data.get("password")
    if username in user_db and user_db[username] == password:
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Wrong username or password")


# UPLOAD PDF
@app.post("/upload-pdf")
async def upload(file: UploadFile = File(...), summary_type: str = "short"):
    params = get_length_params(summary_type)
    if file.content_type != "application/pdf":
        return {"error": "Only PDF allowed"}
    content = await file.read()
    text_data = ""
    with pdfplumber.open(io.BytesIO(content)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_data = text_data + page_text + "\n"
    if not text_data:
        return {"summary": "No readable content"}
    chunks = split_text(text_data)
    summaries = []
    for chunk in chunks:
        result = summarizer(chunk,
                            max_new_tokens=200,
                            **params
                            )
        summaries.append(result[0]["summary_text"])

    final_text = " ".join(summaries)

    final_result = summarizer(final_text,
                              **params,
                              truncation=True
                              )
    #    response = key.responses.create(
    #       model="gpt-4.1-mini",
    #       input=f"Summarize this text:\n\n{data.text}"
    #   )
    return {"filename": file.filename, "message": final_result[0]["summary_text"]}


# reader = PdfReader("file")
# api_key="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"
# key = OpenAI(api_key=api_key)


# SUMMARIZE
@app.post("/summarize")
def summarize(data: TextRequest):
    chunks = split_text(data.text)
    params = get_length_params(data.summary_type)
    summaries = []
    for chunk in chunks:
        result = summarizer(chunk,
                            truncation=True, **params
                            )
        summaries.append(result[0]["summary_text"])

    final_text = " ".join(summaries)

    final_result = summarizer(final_text,
                              truncation=True, **params
                              )
    #    response = key.responses.create(
    #       model="gpt-4.1-mini",
    #       input=f"Summarize this text:\n\n{data.text}"
    #   )
    return {"message": final_result[0]["summary_text"]}


Language = {
    "Marathi": "Helsinki-NLP/opus-mt-en-mr",
    "Hindi": "Helsinki-NLP/opus-mt-en-hi",
    "French": "Helsinki-NLP/opus-mt-en-fr",
}

translation_models = {}


def get_translator(language: str):
    if language not in translation_models:
        model_name = Language[language]
        print(f"Loading model for {language}: {model_name}")
        translation_models[language] = pipeline("translation", model=model_name)
        return translation_models[language]

    # result=translator(data.text)
    # return {"message": result[0]["translation_text"]}

    # sentences = data.text.split(".")
    # translated = []
    # for sentence in sentences:
    #     sentence.strip()
    #     if sentence:
    #         result = translator(sentence, max_length=100)
    #         translated.append(result[0]["translation_text"])
    # final_translation= ". ".join(translated)
    #
    # return {"message": final_translation }


@app.post("/translate")
def translate(data: TranslationRequest):
    translator = get_translator(data.language)
    result = translator(data.text, max_length=500)
    return{"message":result[0]["translation_text"]}


@app.post("/export-pdf")
def export_pdf(data: ExportRequest):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Times", size=14)
    text = data.text
    text = text.encode("latin-1", "replace").decode("latin-1")
    for line in text.split("\n"):
        pdf.multi_cell(0, 10, line)
    pdf.output("summary.pdf")

    return FileResponse("summary.pdf", media_type="application/pdf", filename="summary.pdf")


@app.post("/bullets")
def bullets(data: TextRequest):
    text = data.text
    sentences = text.split(".")
    bullet_point = []
    for sentence in sentences:
        sentence = sentence.strip()
        if sentence:
            bullet_point.append("- " + sentence)
    result = "\n".join(bullet_point)
    return {"message": result}


@app.post("/keywords")
def keywords(data: TextRequest):
    prompt = f""""  Extract 10 important keywords from this text: {data.text}"""
    result = keyword_model(
        prompt,
        max_new_tokens=50
    )
    return {
        "message": result[0]["generated_text"]
    }
