# AI Text Summarizer

AI-powered Text Summarization Web Application built using FastAPI, Hugging Face Transformers, HTML, CSS, and JavaScript.

## Features

- Long and Short Text Summarization
- PDF Upload and Summarization
- Keyword Extraction
- Convert Summary to Bullet Points
- Translate Summary into Multiple Languages
- Export Summary to PDF
- Login Authentication System


## Technologies Used

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- FastAPI
- Hugging Face Transformers
- Python

### NLP Models
- facebook/bart-large-cnn
- google/flan-t5-base
- Helsinki-NLP Translation Models

---

## Supported Languages

- English
- Hindi
- Marathi
- French

---

## Project Structure

```bash
AI-Summary/
│
├── main.py
├── index.html
├── style.css
├── script.js
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Durvesh211/AI-Summary.git
```

### Navigate to Project Folder

```bash
cd AI-Summary
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Backend

```bash
uvicorn main:app --reload
```

Backend runs at:

```bash
http://127.0.0.1:8000
```

---

## Open Frontend

Open:

```bash
index.html
```

in browser.

---

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/login` | POST | User Login |
| `/summarize` | POST | Text Summarization |
| `/upload-pdf` | POST | PDF Summarization |
| `/translate` | POST | Translate Summary |
| `/keywords` | POST | Extract Keywords |
| `/bullets` | POST | Convert to Bullet Points |
| `/export-pdf` | POST | Export Summary PDF |

---

## Demo Credentials

```text
Username: admin
Password: 12345
```
