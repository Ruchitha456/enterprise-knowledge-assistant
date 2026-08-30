# Enterprise Knowledge Assistant

An end-to-end **Retrieval-Augmented Generation (RAG)** application for querying enterprise documents using semantic search and generating grounded, source-cited answers.

## 🚀 Overview

Enterprise information is often distributed across policies, contracts, pricing documents, and other internal files. This application provides a natural-language interface for retrieving and understanding that information.

The system:

* Ingests documents in PDF, DOCX, and XLSX formats
* Splits documents into overlapping chunks
* Generates semantic embeddings
* Stores embeddings and metadata in ChromaDB
* Retrieves relevant document chunks using semantic similarity
* Constructs a grounded context for the LLM
* Uses Google Gemini to generate responses
* Displays the source documents used for each answer
* Abstains when sufficient information is not available

The knowledge base covers **Finance, HR, IT, Legal, and Sales** domains.

---

## 🏗️ Architecture

```text
Documents
    ↓
Document Ingestion
    ↓
Text Chunking
    ↓
Sentence Transformer Embeddings
    ↓
ChromaDB Vector Store
    ↓
Semantic Retrieval
    ↓
Context Construction
    ↓
Grounded Prompt
    ↓
Google Gemini
    ↓
Answer + Source Citations
```

---

## 🛠️ Tech Stack

| Component        | Technology            |
| ---------------- | --------------------- |
| Language         | Python                |
| UI               | Streamlit             |
| Embeddings       | Sentence Transformers |
| Embedding Model  | all-MiniLM-L6-v2      |
| Vector Database  | ChromaDB              |
| LLM              | Google Gemini         |
| PDF Processing   | PyPDF                 |
| DOCX Processing  | python-docx           |
| Excel Processing | OpenPyXL              |
| Configuration    | python-dotenv         |

---

## 🔍 Retrieval Pipeline

### 1. Document Ingestion

Enterprise documents are loaded from PDF, DOCX, and XLSX files.

### 2. Chunking

Documents are divided into overlapping chunks to preserve contextual information during retrieval.

### 3. Embeddings

Each chunk is converted into a **384-dimensional semantic vector** using `all-MiniLM-L6-v2`.

### 4. Vector Storage

Embeddings, document content, and metadata are stored in ChromaDB.

### 5. Semantic Retrieval

A user's question is converted into an embedding and compared against stored document vectors to retrieve the most relevant chunks.

### 6. Context Construction

Retrieved chunks are assembled into structured context before being passed to the LLM.

---

## 🤖 Grounded Generation

Retrieved context is passed to Google Gemini with explicit grounding instructions.

The model is instructed to:

* Answer using only the retrieved context
* Avoid outside knowledge
* Avoid unsupported claims
* Cite the source document
* State when sufficient information cannot be found

This approach keeps generated responses grounded in the enterprise knowledge base and helps reduce hallucination.

---

## 🛡️ Abstention & Hallucination Control

The application includes negative test cases to verify that unsupported questions do not result in fabricated answers.

**Example question:**

> What is the company's policy for pet insurance?

**Response:**

> I could not find sufficient information in the knowledge base.

This provides an explicit fallback when the required information is not available in the retrieved knowledge base.

---

## 📊 Retrieval Evaluation

The retrieval pipeline was evaluated using five test cases covering both answerable and unanswerable queries.

| Metric                     |    Result |
| -------------------------- | --------: |
| Hit@1                      |  **100%** |
| Hit@3                      |  **100%** |
| Hit@5                      |  **100%** |
| Mean Reciprocal Rank (MRR) | **1.000** |
| Abstention Accuracy        |  **100%** |

### Evaluation Coverage

The evaluation includes:

* Finance policy retrieval
* International travel policy retrieval
* Sales pricing retrieval
* Unknown-topic queries
* Ambiguous queries

Evaluation is implemented in `src/retrieval/evaluate_retrieval.py`.

---

## 💡 Sample Queries

### Finance Policy

**Question**

> What is the limit for client meals?

**Answer**

> The standard limit for client meals is $100 per person. Expenses above this limit require Director approval.

**Source:** `Finance\ExpensePolicy.pdf`

---

### International Travel

**Question**

> What are the rules for international business travel?

The assistant retrieves the relevant travel policy and provides information regarding passport validity, visa requirements, travel advisories, and required approvals.

**Source:** `Finance\TravelPolicy.docx`

---

### Sales Pricing

**Question**

> What is the current OrbitSuite pricing?

The system retrieves relevant 2026 pricing and discount information and generates a grounded response based on the retrieved documents.

**Sources:**

* `Sales\Pricing2026.pdf`
* `Sales\Discounts.xlsx`

---

### Unsupported Query

**Question**

> What is the company's policy for pet insurance?

**Response**

> I could not find sufficient information in the knowledge base.

---

## 🖥️ Application

The project includes an interactive Streamlit interface where users can:

* Ask natural-language questions
* View AI-generated answers
* Inspect retrieved source documents
* Review retrieval metadata
* Verify the information behind each response

Run the application with:

```bash
streamlit run app.py
```

---

## 📸 Screenshots

### Client Meal Policy

![Client Meal Policy](screenshots/01_client_meals_answer.png)

### International Travel Policy

![International Travel Policy](screenshots/02_international_travel_answer.png)

### OrbitSuite Pricing

![OrbitSuite Pricing](screenshots/03_orbitsuite_pricing_answer.png)

### Abstention / No Answer

![Abstention](screenshots/04_abstention_no_answer.png)

### Retrieval Evaluation

![Retrieval Evaluation](screenshots/05_retrieval_evaluation.png)

---

## ⚙️ Setup

### Prerequisites

* Python 3.10+
* Google Gemini API key

### Installation

Clone the repository:

```bash
git clone https://github.com/Ruchitha456/enterprise-knowledge-assistant.git
cd enterprise-knowledge-assistant
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Run the application:

```bash
streamlit run app.py
```

---

## 🧪 Evaluation

Run the retrieval evaluation:

```bash
python -m src.retrieval.evaluate_retrieval
```

Run the complete RAG pipeline test:

```bash
python -m src.generation.test_rag_pipeline
```

---

## 🔐 Security

API credentials are stored using environment variables and excluded from version control.

The repository excludes sensitive and generated files such as:

* `.env`
* `.venv/`
* `chroma_db/`
* Python cache files

through `.gitignore`.

---

## 🔮 Future Enhancements

* Hybrid semantic + keyword retrieval
* Cross-encoder reranking
* Conversational memory
* Role-based document access
* Azure AI Search integration
* Production deployment and monitoring

---

## 👩‍💻 Author

**Ruchitha**

Machine Learning Engineer | Data Scientist | AI/ML & GenAI

This project demonstrates practical experience in **RAG architecture, semantic search, vector databases, LLM integration, grounded generation, hallucination control, and retrieval evaluation**.
