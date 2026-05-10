
//LOGIN FUNCTION

async function login(){
    const username=document.getElementById("username").value;
    const password=document.getElementById("password").value;

    const response = await fetch("http://127.0.0.1:8000/login",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body: JSON.stringify({username:username, password:password})
    });

    const data = await response.json();

    if(response.ok){
        document.getElementById("loginSection").style.display="none";
        document.getElementById("mainApp").style.display="block";
    } else {
        document.getElementById("login-error").innerText = data.detail;
    }
}

// UPLOAD FILE
const uploadBox = document.getElementById("uploadBox");
const fileInput = document.getElementById("fileInput");
uploadBox.addEventListener("click",()=>fileInput.click());

// SWITCH INPUT
const textInput=document.getElementById("textInput")
const pdfInput=document.getElementById("pdfInput")

const pdfSection=document.getElementById("pdfSection")
const textSection=document.getElementById("textSection")

textInput.addEventListener("click",()=>{textSection.style.display="block";
pdfSection.style.display="none";
});

pdfInput.addEventListener("click",()=>{textSection.style.display="none";
pdfSection.style.display="block";
});

// HANDLE SUMMARY
async function handleSummarize(type){
    const fileInput = document.getElementById("fileInput");
    const file_input =  fileInput.files[0];
    if (file_input){
    await uploadPdf(file_input,type);
    }else{
    await summarizeText(type);
    }
}

// SUMMARIZE TEXT
async function summarizeText(type){
    const text = document.getElementById("input_text").value;
    document.getElementById("output").innerText = "Summarizing...";

    const response = await fetch("http://127.0.0.1:8000/summarize",
    {method:"POST",headers:{"Content-type":"application/json" },
    body:JSON.stringify({text:text,summary_type:type})
    });
    const data = await response.json();

    document.getElementById("output").innerText =data.message;
    }

// UPLOAD PDF
async function uploadPdf(file_input,type){
    if(!file_input){
        alert("Please give PDF")
        return;
        }
    const formData = new FormData();
    formData.append("file",file_input);

    document.getElementById("output").innerText="Processing..."
    const response = await fetch(`http://127.0.0.1:8000/upload-pdf?summary_type=${type}`, {
        method: "POST",body:formData});

    const data = await response.json();

    document.getElementById("output").innerText=data.message;

    }

// EXPORT TO PDF
async function exportToPdf(){
    const text = document.getElementById("output").innerText;
    const response = await fetch("http://127.0.0.1:8000/export-pdf",
    {method:"POST", headers:{"Content-Type": "application/json"},
    body:JSON.stringify({text:text})
    });
    const blob = await response.blob();

    const url= window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "summary.pdf";
    document.body.appendChild(a);
    a.click();
    a.remove();
}

// CONVERT TO BULLET POINTS
async function BulletPoints(){
    const text = document.getElementById("output").innerText;
    document.getElementById("keyword-output").innerText = "Converting to bullet points...";
    const response = await fetch(
    "http://127.0.0.1:8000/bullets",
    {method:"POST",
    headers: {"Content-Type":"application/json"},
    body:JSON.stringify({text:text})
    }
    );

    const data = await response.json();
    document.getElementById("keyword-output").innerText=data.message;
}

//KEYWORDS EXTRACTION
async function extractKeywords(){
    const text = document.getElementById("input_text").value;

    const response = await fetch(
        "http://127.0.0.1:8000/keywords",
        {
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },
            body: JSON.stringify({text:text})
        }
    );

    const data = await response.json();

    document.getElementById("extract_keyword").innerText = data.message;
}

// SUMMARY TRANSLATION
async function translateSummary(){
    const text = document.getElementById("output").innerText;
    if(!text){
    alert("Please generate summary first");
    return ;
    }

    const language= document.getElementById("select_language").value;

    if(language=="English"){
        alert("Language is already in English");
        return;
    }

    document.getElementById("translation-output").innerText = `Translating to ${language}...`;

    const response = await fetch ("http://127.0.0.1:8000/translate",
    {method:"POST", headers:{"Content-Type": "application/json"},
    body:JSON.stringify({text:text, language:language})
    }
    );
     const data = await response.json();

    document.getElementById("translation-output").innerText = data.message;
}
