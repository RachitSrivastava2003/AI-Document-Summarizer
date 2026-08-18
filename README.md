# AI Document Summarizer

A Retrieval-Augmented Generation (RAG) based document summarization and question-answering system using LangChain, HuggingFace embeddings, and Ollama LLM.

## 📋 Overview

This project enables users to upload PDF documents and ask questions about them. The system uses a multi-stage pipeline to process documents, create embeddings, retrieve relevant content, and generate accurate answers using an LLM.

## 🏗️ Architecture

The system follows a modular pipeline architecture with the following stages:

### 1. **Document Loading** (`langChainLoader_Stage.py`)
- Loads PDF files from the `Documents/` folder
- Uses PyMuPDF (fitz) for PDF text extraction
- Converts pages into LangChain Document objects with metadata (page number, source)

### 2. **Chunking** (`Chunking_Stage.py`)
- Splits documents into manageable chunks using RecursiveCharacterTextSplitter
- Default configuration: 1000 character chunks with 200 character overlap
- Maintains metadata for tracking source and page numbers

### 3. **Embedding** (`Embedding_Stage.py`)
- Creates vector embeddings using HuggingFace model: `BAAI/bge-small-en-v1.5`
- Normalizes embeddings for semantic similarity
- Runs on CPU by default

### 4. **Vector Retrieval** (`VectorRetrival_Stage.py`)
- Uses FAISS (Facebook AI Similarity Search) for fast vector similarity search
- Retrieves top-3 most relevant documents for user queries
- Returns documents with metadata (page number and source)

### 5. **Summarization** (`Summarize_stage.py`)
- Generates document summaries based on user queries
- Uses Ollama LLM (qwen3:4b model)
- Ensures answers are grounded in provided context

### 6. **RAG Pipeline** (`Rag_Stage.py`)
- Main orchestration script that ties all stages together
- Takes user queries and generates answers using retrieved context
- Includes source attribution for answer validation

## 📁 Project Structure

```
AI-Document-Summarizer/
├── langChainLoader_Stage.py    # PDF document loading
├── Chunking_Stage.py           # Text chunking logic
├── Embedding_Stage.py          # Vector embedding creation
├── VectorRetrival_Stage.py     # Semantic search and retrieval
├── Summarize_stage.py          # Document summarization
├── Rag_Stage.py                # Main RAG pipeline (entry point)
├── Documents/                  # Input PDF files directory
├── Testing/                    # Test scripts
│   ├── pdfLoaderTesting.py    # PDF loading tests
│   ├── SimilaritySearch_Testing.py
│   ├── testOlama.py           # LLM integration tests
│   └── VectorSearch_Testing.py
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Ollama (for LLM inference)

### Installation

1. **Clone the repository**
   ```bash
   cd AI-Document-Summarizer
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install langchain langchain-text-splitters langchain-huggingface langchain-community langchain-ollama pymupdf faiss-cpu
   ```

4. **Set up Ollama**
   - Download and install Ollama from https://ollama.ai
   - Pull the required model:
     ```bash
     ollama pull qwen3:4b
     ```

### Usage

1. **Add PDF Documents**
   - Place your PDF files in the `Documents/` folder

2. **Run the RAG Pipeline**
   ```bash
   python Rag_Stage.py
   ```

3. **Ask Questions**
   - Enter your query at the prompt
   - The system will retrieve relevant content and generate an answer
   - Include "summary" or "Summarize" in your query for document summarization

## 🔧 Configuration

### Chunking Parameters
- **Chunk Size**: 1000 characters (adjustable in `Embedding_Stage.py`)
- **Overlap**: 200 characters (helps maintain context continuity)

### Embedding Model
- **Model**: `BAAI/bge-small-en-v1.5`
- **Device**: CPU (can be changed to GPU)
- **Normalization**: Enabled

### Vector Retrieval
- **Database**: FAISS
- **Top Results**: 3 documents (adjustable in `VectorRetrival_Stage.py`)
- **Search Type**: Similarity search

### LLM Configuration
- **Model**: qwen3:4b (via Ollama)
- **Temperature**: 0 (deterministic responses)
- **Think Mode**: Disabled

## 📊 Features

✅ **PDF Document Processing** - Automatic PDF loading and parsing
✅ **Intelligent Chunking** - Preserves context with overlapping chunks
✅ **Semantic Search** - Fast vector similarity search using FAISS
✅ **Context-Aware Answers** - Generates answers based on retrieved documents
✅ **Source Attribution** - Tracks document source and page numbers
✅ **Summarization** - Dedicated summarization mode for documents
✅ **Modular Design** - Easy to extend and customize stages

## 🧪 Testing

The `Testing/` folder contains test scripts for validating individual components:

- `pdfLoaderTesting.py` - Test PDF loading functionality
- `SimilaritySearch_Testing.py` - Test vector similarity search
- `testOlama.py` - Test Ollama LLM integration
- `VectorSearch_Testing.py` - Test vector search results

Run tests individually:
```bash
python Testing/pdfLoaderTesting.py
```

## 🔄 How It Works

1. **User Input** → Asks a question about uploaded PDFs
2. **Vector Embedding** → Converts query to embeddings
3. **Semantic Search** → Retrieves top-3 similar documents
4. **Context Building** → Combines retrieved documents
5. **LLM Processing** → Generates answer using context
6. **Output** → Returns answer with source attribution

## 🛠️ Technology Stack

- **LangChain** - LLM orchestration and RAG framework
- **HuggingFace** - Pre-trained embedding models
- **FAISS** - Vector similarity search
- **Ollama** - Local LLM inference
- **PyMuPDF** - PDF document processing

## 📝 Notes

- Documents must be in PDF format
- Ensure Ollama service is running before executing the pipeline
- The system retrieves top-3 documents for each query (adjustable)
- Metadata tracking allows source verification for answers

## 🤝 Contributing

Feel free to extend the pipeline by:
- Adding support for additional document formats
- Integrating different LLM models
- Implementing advanced chunking strategies
- Adding query preprocessing/optimization

## 📄 License

[Specify your license here]

## 📧 Contact

[Your contact information]

---

**Last Updated**: 2026-08-18
**Version**: 1.0
