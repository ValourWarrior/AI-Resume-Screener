# AI-Powered Resume Screener

An intelligent resume screening application that leverages Natural Language Processing (NLP) and Sentence-BERT to rank resumes based on semantic similarity to a job description and skill matching.

## Features

- **Upload Job Description**: Paste text or upload a PDF.
- **Upload Resumes**: Bulk upload candidate resumes in PDF format.
- **AI Analysis**: Computes semantic similarity using S-BERT (`all-MiniLM-L6-v2`).
- **Skill Extraction**: Identifies matching and missing skills instantly using spaCy and a custom skills taxonomy.
- **Experience Extraction**: Intelligently parses candidate experience (total years, per-skill experience) and matches it to JD requirements.
- **Smart Ranking**: Ranks candidates using a combined weighted score (50% Semantic Similarity + 30% Skill Match + 20% Experience Match).
- **Analytics Dashboard**: Visualizes score distributions, most frequent missing skills, and top candidates using interactive charts.
- **Evaluation Metrics & Optimization**: Built-in API endpoints to evaluate the screener's performance (Accuracy, F1, Precision, Recall) against human ground-truth and automatically optimize the scoring threshold.
- **Modern UI**: Dark/light mode, drag-and-drop file upload, animated transitions, and professional design built with Next.js & Tailwind CSS.

## Technology Stack

- **Backend**: Python 3.10+, FastAPI, `sentence-transformers`, `spacy`, `pdfplumber`
- **Frontend**: Next.js 14 (App Router), TypeScript, Tailwind CSS, Framer Motion
- **Deployment**: Docker & Docker Compose

## Prerequisites

- Docker and Docker Compose installed on your system.

## Setup Instructions

### 1. Running with Docker (Recommended)

1. Navigate to the project root directory:
   ```bash
   cd "C:\Users\Yashdeep\Desktop\SEM 6\DL\MINI"
   ```

2. Build and start the containers using Docker Compose:
   ```bash
   docker-compose up --build
   ```

3. Access the application:
   - Frontend: http://localhost:3000
   - Backend API Docs: http://localhost:8000/docs

### 2. Running Locally (Without Docker)

#### Backend Setup
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```
4. Start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup
1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the Next.js development server:
   ```bash
   npm run dev
   ```

## Usage

1. Open http://localhost:3000 in your browser.
2. In the "Job Description" panel, either paste the JD text or upload a JD PDF.
3. In the "Candidate Resumes" panel, click or drag-and-drop to upload multiple candidate resumes (PDF format).
4. Click the **Analyze Candidates** button.
5. Wait for the AI model to process the text and generate scores.
6. View the detailed ranking results and export them as a CSV if needed!
