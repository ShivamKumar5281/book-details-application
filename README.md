# 📚 RAG-Based Knowledge Retrieval Application
This application is a Retrieval-Augmented Generation (RAG) system designed to answer questions based on your own documents (PDFs/books).

## Table of Contents
- <a href="#overview"> Overview </a>
- <a href= "#aim-to-generate-this-application"> Aim to generate this application </a>
- <a href= "#architecture">How It Works (Step-by-Step) </a>
- <a href= "#search-agent">Upload Document </a>
- <a href= "#reader-agent"> Text Chunkingt </a>
- <a href= "#writer-agent"> Embedding Generation </a>
- <a href= "#critic-agent">Vector Storage (Chroma DB) </a>
- <a href= "#workflow"> Query Processing </a>

- <a href= "#tech-stack"> Similarity Matching </a>
- <a href= "#project-structure"> Answer Generation </a>
- <a href= "#installation"> 📂 Project Flow </a>
- <a href= "#environment-variables"> Environment Variables </a>
- <a href= "#usage"> Tech Stack </a>
- <a href= "license">License </a>


<h2> <a class="a1" id="overview"> </a> 🚀 Overview </h2>

This application is a Retrieval-Augmented Generation (RAG) system designed to answer questions based on your own documents (PDFs/books).

Large Language Models (LLMs) like Mistral are powerful, but they do not have knowledge of your private data, organizational documents, or specific books. This app solves that problem.

👉 You upload your document → the system processes it → and then you can ask questions and get accurate, context-aware answers.

The result is a more structured, explainable, and scalable approach to automated research and report generation.

<h2> <a class="a2" id="aim-to-generate-this-application"> </a> Aim to create this application </h2>
Enable LLMs to answer questions from custom knowledge sources
Avoid hallucination by grounding responses in real document data
Provide fast, relevant answers using vector similarity search
<h2> <a class="a3" id="architecture"> </a> 🧠 How It Works (Step-by-Step) </h2>
The system is composed of four core agents:
<h2> <a class="a4" id="search-agent"> </a> 1. 📥 Upload Document </h2>

User uploads a PDF / book
The system extracts text from the document

<h2> <a class="a5" id="reader-agent"> </a> 2. ✂️ Text Chunking </h2>

Extracted text is split into smaller chunks
This ensures:
Better embedding quality
Efficient retrieval
Context preservation
<h2> <a class="a6" id="writer-agent"> </a> 3. 🔢 Embedding Generation </h2>

Each chunk is converted into a vector embedding
Uses HuggingFace embedding models


<h2> <a class="a7" id="critic-agent"> </a> 4. 🗄️ Vector Storage (Chroma DB) </h2>

All embeddings are stored in Chroma Vector Database
Enables fast similarity search

<h2> <a class="a10" id="workflow"> </a>❓ Query Processing </h2>

User enters a question
The query is:
Processed
Converted into an embedding vector



<h2> <a class="tech-stack" id="tech-stack"> </a> 6. 🔍 Similarity Matching </h2>

Query vector is compared with stored vectors in Chroma DB
System retrieves Top 3 most relevant chunks

<h2> <a class="project-structure" id="project-structure"> </a>🤖 Answer Generation </h2>
Retrieved chunks are passed to Mistral AI (LLM)
LLM generates a context-aware, accurate answer

<h2> <a class="installatione" id="installation"> </a> 📂 Project Flow </h2>

User Upload PDF
       ↓ 
Text Extraction 
       ↓ 
Text Chunking
       ↓
Embeddings Creation 
       ↓ 
Store in Chroma DB 
       ↓ 
User Query
       ↓ 
Query Embedding 
       ↓
Similarity Search (Top 3) 
       ↓ 
Context + Query → Mistral 
       ↓ 
Final Answer

<h2> <a class="environment-variables" id="environment-variables"> </a> 🔐 Environment Variables </h2>
Create a .env file and add your API keys:

- MISTRAL_API_KEY=your_key_here


<h2> <a class="usage" id="usage"> </a> Tech Stack </h2>
Frontend: Streamlit
Backend: Python
Framework: LangChain
Vector Database: ChromaDB
Embeddings: HuggingFace (Sentence Transformers)
LLM: Mistral AI
PDF Processing: PyPDF / PDFPlumber , Text splitter

<h2> <a class="license" id="license"> </a> 📜 License </h2>
This project is open-source and available under the MIT License.





