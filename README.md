# BankOps AI
Intelligent Banking Operations Agent
# 🏦 BankOps AI – AI-Powered Banking Document Intelligence

BankOps AI is an AI-powered document intelligence application designed to help banking professionals quickly find and understand information from banking documents.

Users can upload multiple PDF documents, ask questions in natural language, and receive context-aware answers with supporting document references.

## 🚀 Project Overview

Banking organizations handle large volumes of documents, including KYC policies, compliance guidelines, operational manuals, and banking procedures.

Manually searching through these documents can be time-consuming.

BankOps AI simplifies this process by providing an intelligent document assistant that retrieves relevant information and generates answers based on uploaded documents.

## ✨ Key Features

- **PDF Document Upload:** Upload banking policies and operational documents.
- **Multi-Document Support:** Manage and query multiple uploaded documents.
- **AI-Powered Q&A:** Ask questions using natural language.
- **Semantic Search:** Retrieve relevant content based on meaning and context.
- **Context-Aware Responses:** Generate answers grounded in retrieved document content.
- **Source References:** Display supporting document and page references.
- **Document Management:** View and delete uploaded documents.

## 🧠 How It Works

BankOps AI follows a Retrieval-Augmented Generation (RAG) workflow.

1. **Document Upload:** Users upload PDF documents.
2. **Text Extraction:** Extract text and page information from PDFs.
3. **Text Chunking:** Split extracted content into smaller, manageable chunks.
4. **Embedding Generation:** Convert text chunks into vector embeddings.
5. **Vector Storage:** Store embeddings and document metadata.
6. **Semantic Retrieval:** Find relevant chunks based on the user's question.
7. **AI Response Generation:** Generate an answer using the retrieved context.
8. **Source Attribution:** Provide supporting document and page references.

## 🏗️ Architecture

```text
                 User
                   |
                   v
            Streamlit UI
                   |
                   v
              FastAPI
                   |
          +--------+--------+
          |                 |
          v                 v
     PDF Processing    Question Input
          |                 |
          v                 v
     Text Extraction   Query Embedding
          |                 |
          v                 v
      Text Chunking    Semantic Search
          |                 |
          v                 v
      Embeddings <---- PostgreSQL
          |             + pgvector
          v                 |
      Vector Storage        |
                            v
                    Relevant Context
                            |
                            v
                       Gemini LLM
                            |
                            v
                    AI-Generated Answer
                            |
                            v
                      Streamlit UI
```

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| Large Language Model | Google Gemini |
| Embeddings | Gemini Embeddings |
| RAG Framework | Custom RAG Pipeline |
| Database | PostgreSQL |
| Vector Search | pgvector |
| PDF Processing | PyMuPDF |
| Cloud Database | Neon |
| Backend Deployment | Render |
| Frontend Deployment | Streamlit Community Cloud |
| Version Control | Git & GitHub |

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application health/status |
| GET | `/health/live` | Liveness check |
| POST | `/upload` | Upload PDF documents |
| GET | `/documents` | List uploaded documents |
| DELETE | `/documents/{document_id}` | Delete a document |
| GET | `/insights` | Retrieve document insights |
| POST | `/ask` | Ask questions about documents |

Interactive API documentation:

[Open Swagger API Documentation](https://bankops-ai.onrender.com/docs)

## ⚙️ Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/arun9000/bankops-ai.git
cd bankops-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file and configure the following values:

```env
DB_HOST=your_neon_host
DB_PORT=5432
DB_NAME=neondb
DB_USER=your_database_user
DB_PASSWORD=your_database_password
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your `.env` file or expose API keys and database credentials.

### 5. Start the Backend

```bash
uvicorn backend.app.main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

Swagger documentation:

```text
http://localhost:8000/docs
```

### 6. Start the Frontend

Run the Streamlit application using its frontend entry-point file:

```bash
streamlit run <your_streamlit_entry_file.py>
```

## ☁️ Deployment

The application is deployed using cloud services.

| Component | Deployment |
|---|---|
| Backend API | Render |
| Database | Neon PostgreSQL |
| Frontend | Streamlit Community Cloud |

**Live Backend:**  
https://bankops-ai.onrender.com

**API Documentation:**  
https://bankops-ai.onrender.com/docs

**GitHub Repository:**  
https://github.com/arun9000/bankops-ai

## 🎯 Real-World Use Cases

- Finding KYC verification requirements.
- Understanding banking policies and procedures.
- Retrieving information from compliance documents.
- Searching operational guidelines.
- Supporting employees with document-based queries.

## 🔮 Future Enhancements

- Support for additional document formats.
- Role-based access control.
- Conversation history and session management.
- Advanced document analytics.
- Improved retrieval and response evaluation.
- Integration with enterprise banking applications.

## 👨‍💻 Author

**C. Arun Kumar**

Software Developer | AI Engineering Enthusiast | Generative AI

[LinkedIn](https://www.linkedin.com/in/arun-kumar-c-0a8124193) | [GitHub](https://github.com/arun9000)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.

*Built to explore practical applications of Generative AI in banking operations.*
