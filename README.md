# RAG-Based Customer Support Assistant using LangGraph & HITL

## Project Overview

This project is a Retrieval-Augmented Generation (RAG) based Customer Support Assistant designed using LangChain, LangGraph, and ChromaDB.

The system processes a PDF knowledge base, retrieves relevant information using vector embeddings, and generates contextual responses for customer queries. It also includes conditional routing and Human-in-the-Loop (HITL) escalation for handling low-confidence or complex queries.

---

# Features

- PDF Knowledge Base Processing
- Document Chunking & Embedding Generation
- ChromaDB Vector Storage
- Context-Aware Retrieval
- LangGraph Workflow Orchestration
- Conditional Query Routing
- Human-in-the-Loop (HITL) Escalation
- Modular Project Structure
- Scalable RAG Pipeline

---

# Tech Stack

- Python
- LangChain
- LangGraph
- ChromaDB
- HuggingFace Embeddings
- PyPDF
- VS Code

---

# Project Architecture

```text
PDF Document
      ↓
Document Loader
      ↓
Chunking
      ↓
Embedding Generation
      ↓
ChromaDB Vector Store
      ↓
Retriever
      ↓
LangGraph Workflow
      ↓
Conditional Routing
      ↓
Response / HITL Escalation
```

---

# Folder Structure

```bash
RAG_Customer_Support/
│
├── data/
│   └── support_manual.pdf
│
├── chroma_db/
│
├── ingestion/
│   ├── loader.py
│   ├── chunking.py
│   └── embedding.py
│
├── retrieval/
│   └── retriever.py
│
├── graph/
│   ├── workflow.py
│   ├── nodes.py
│   └── routing.py
│
├── hitl/
│   └── escalation.py
│
├── app/
│   └── main.py
│
├── docs/
│   ├── HLD.pdf
│   ├── LLD.pdf
│   └── Technical_Documentation.pdf
│
├── requirements.txt
└── README.md
```

---

# Workflow

## Step 1: PDF Loading
The PDF knowledge base is loaded using PyPDFLoader.

## Step 2: Chunking
The document is divided into smaller chunks using RecursiveCharacterTextSplitter.

## Step 3: Embedding Generation
Embeddings are created using HuggingFace embedding models.

## Step 4: Vector Storage
Embeddings are stored in ChromaDB for semantic retrieval.

## Step 5: Query Retrieval
Relevant chunks are retrieved based on user queries.

## Step 6: LangGraph Workflow
LangGraph manages query flow and conditional routing.

## Step 7: HITL Escalation
Queries with insufficient context are escalated to human support.

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/RAG_Customer_Support.git
```

## Move to Project Folder

```bash
cd RAG_Customer_Support
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Project

```bash
python app/main.py
```

---

# Sample Queries

- How do I reset my password?
- What is the refund policy?
- How can I contact customer support?

---

# Learning Outcomes

Through this project, I learned:

- Retrieval-Augmented Generation (RAG)
- Vector Databases using ChromaDB
- Workflow orchestration using LangGraph
- Embedding generation and retrieval pipelines
- Conditional routing in AI systems
- Human-in-the-Loop (HITL) implementation
- AI system architecture design

---

# Future Enhancements

- Multi-document support
- Web UI integration
- Real-time chat interface
- Feedback-based learning
- Cloud deployment
- Memory-enabled assistant

---

# Author

Apurva Davakhar

Electronics & Telecommunication Engineering  
Machine Learning & Generative AI Enthusiast
