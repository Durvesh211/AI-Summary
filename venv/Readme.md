AI Agent for Text Summarization

An AI-powered web application that summarizes text and PDF documents using Natural Language Processing (NLP).
The project supports:

Text summarization
PDF summarization
Long and short summaries
Keyword extraction
Bullet point conversion
Multi-language translation
Export summary to PDF
Simple login authentication

Frontend is built using HTML, CSS, and JavaScript, while the backend uses FastAPI and Hugging Face Transformer.


Features
Text Summarization

Users can enter text and generate:

Short summary
Long summary
PDF Summarization

Upload PDF documents and generate summaries automatically.

Keyword Extraction

Extracts important keywords from the input text.

Bullet Point Conversion

Converts generated summaries into bullet points.

Translation Support

Translate summaries into:

Marathi
Hindi
French
Export to PDF

Download generated summaries as PDF files.

Login Authentication

Simple username-password based login system.


Technologies Used
Frontend
HTML5
CSS3
JavaScript
Backend
FastAPI
Hugging Face Transformers
pdfplumber
FPDF
NLP Models
facebook/bart-large-cnn → Summarization
google/flan-t5-base → Keyword Extraction
Helsinki-NLP/opus-mt-* → Translation


Project Structure
project/
│
├── index.html
├── style.css
├── script.js
├── backend.py
├── requirements.txt
└── README.md


Installation and Setup
1. Clone the Repository
git clone https://github.com/your-username/ai-text-summarizer.git

cd ai-text-summarizer
2. Create Virtual Environment
Windows
python -m venv venv

venv\Scripts\activate
Mac/Linux
python3 -m venv venv

source venv/bin/activate
3. Install Dependencies
pip install -r requirements.txt
Required Python Packages

Create a requirements.txt file with:

fastapi
uvicorn
transformers
torch
pdfplumber
fpdf
python-multipart
Running the Backend Server
uvicorn backend:app --reload

Backend runs at:

http://127.0.0.1:8000
Running the Frontend

Open index.html in your browser.

Or use VS Code Live Server extension.

Default Login Credentials
Username: admin
Password: 12345

OR

Username: user
Password: qwerty

![img.png](img.png)

API Endpoints
Method	Endpoint	Description
GET	/	Check backend
POST	/login	User login
POST	/summarize	Summarize text
POST	/upload-pdf	Summarize PDF
POST	/translate	Translate summary
POST	/keywords	Extract keywords
POST	/bullets	Convert to bullet points
POST	/export-pdf	Export summary to PDF