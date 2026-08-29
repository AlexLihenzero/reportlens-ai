# ReportLens AI

**AI-powered document summarization for clear, structured business insights.**

ReportLens AI is a Python-based document summarization tool that uses a large language model (LLM) through the Groq API to transform raw documents into concise, structured summaries.

The project demonstrates a modular approach to document processing, separating document loading, text cleaning, validation, prompt management, AI processing, and output generation into dedicated components.

---

## Overview

Long business and technical reports can contain valuable information that is difficult to review quickly.

ReportLens AI provides a simple automated workflow:

**Document → Clean → Validate → Summarize with AI → Save Summary**

The current version processes a text document and generates a structured summary containing key findings, priority actions, and a conclusion.

---

## Features

* Load text documents from the local filesystem
* Clean and normalize document text
* Validate documents before processing
* Generate AI-powered summaries using the Groq API
* Use structured prompts to guide summary generation
* Save generated summaries as text files
* Modular Python project architecture
* Environment-variable based API key configuration
* Git-safe configuration using `.gitignore`

---

## Architecture

```text
                    ┌─────────────────────┐
                    │   Input Document    │
                    │   document/*.txt    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Document Loader   │
                    │     loader.py       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    Text Cleaner     │
                    │     cleaner.py      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Document Validator  │
                    │    validator.py     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Prompt Manager    │
                    │      prompt.py      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     AI Engine       │
                    │    ai_engine.py     │
                    │      Groq LLM       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Output Writer     │
                    │ output_writer.py    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  Generated Summary  │
                    │ output/summary.txt  │
                    └─────────────────────┘
```

---

## Project Structure

```text
ai-report-summarizer/
│
├── document/
│   └── sample.txt
│
├── output/
│   └── summary.txt
│
├── summarizer/
│   ├── __init__.py
│   ├── ai_engine.py
│   ├── cleaner.py
│   ├── loader.py
│   ├── output_writer.py
│   ├── prompt.py
│   └── validator.py
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

## How It Works

### 1. Document Loading

`loader.py` reads the source document from the filesystem using UTF-8 encoding.

### 2. Text Cleaning

`cleaner.py` removes unnecessary leading and trailing whitespace and normalizes excessive whitespace within the document.

### 3. Document Validation

`validator.py` checks whether the document contains enough content to be processed.

The current implementation requires more than 50 words.

### 4. Prompt Processing

`prompt.py` contains the instructions provided to the language model, guiding it to produce a structured summary.

### 5. AI Summarization

`ai_engine.py` connects to the Groq API and sends the cleaned document together with the summarization prompt to the selected LLM.

### 6. Output Generation

`output_writer.py` saves the generated summary to:

```text
output/summary.txt
```

---

## Technologies

* **Python 3**
* **Groq API**
* **Large Language Models (LLMs)**
* **python-dotenv**
* **Git & GitHub**

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/ai-report-summarizer.git
cd ai-report-summarizer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key_here
```

**Important:** Never commit your `.env` file or expose your API key publicly.

The `.gitignore` file is configured to prevent `.env` from being tracked by Git.

---

## Running the Application

With the virtual environment activated, run:

```powershell
python main.py
```

A successful execution produces:

```text
Summary saved successfully!
```

The generated summary can then be found at:

```text
output/summary.txt
```

---

## Example Workflow

Input:

```text
document/sample.txt
```

Processing:

```text
Load Document
      ↓
Clean Text
      ↓
Validate Document
      ↓
Send to Groq LLM
      ↓
Generate Structured Summary
      ↓
Save Result
```

Output:

```text
output/summary.txt
```

---

## Current Limitations

The current version is intentionally lightweight and focuses on the core summarization pipeline.

Current limitations include:

* Text documents are the primary supported input format
* Input and output paths are currently defined in `main.py`
* There is no graphical user interface
* There is no automated test suite yet
* Error handling can be expanded for production use

## Future Improvements

Potential future development includes:

* PDF document support
* Multiple document formats
* Streamlit web interface
* Configurable input and output paths
* Improved error handling and logging
* Automated tests
* Batch document processing
* More advanced document analysis
* Summary export to additional formats
* Document history and management
* Specialized analysis for accounting, financial, and business reports

---

## Security

ReportLens AI uses an API key to communicate with the Groq API.

API credentials should always be stored in environment variables and should never be hard-coded into source files or committed to a public repository.

---

## Project Status

**Current status: Functional prototype**

The core document-to-summary pipeline is implemented and operational.

The project is structured to allow additional document-processing and AI capabilities to be introduced incrementally, with a potential focus on business, accounting, and financial-report analysis.

---

## Author

**Alex Lihenzero**

AI & Software Developer with a background in **accounting, AI, and software development**.

ReportLens AI reflects an interest in combining AI and programming with practical business applications, with future development potentially focused on intelligent analysis and summarization of **accounting and financial reports**.
