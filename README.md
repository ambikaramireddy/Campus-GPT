# 🎓 CampusGPT

### AI-Powered College Information Assistant using Retrieval-Augmented Generation (RAG)

<p align="center">
  <b>Ask questions. Retrieve relevant college information. Get clear, context-grounded AI answers.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Streamlit-Frontend-red?style=for-the-badge&logo=streamlit">
  <img src="https://img.shields.io/badge/LangChain-RAG-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/ChromaDB-VectorDB-purple?style=for-the-badge">
  <img src="https://img.shields.io/badge/HuggingFace-Embeddings-yellow?style=for-the-badge&logo=huggingface">
  <img src="https://img.shields.io/badge/Groq-LLM-black?style=for-the-badge">
</p>

---

## 📌 1. Business Objective

The business objective of CampusGPT is to make college-related information easier and faster for students to access.

Institutional information is generally distributed across multiple documents, including admission details, fee structures, department information, faculty details, placement reports, academic information and campus facilities.

CampusGPT provides a conversational interface where students can ask questions in natural language and receive understandable answers based on information retrieved from college documents.

It reduces the effort required to manually search through multiple PDFs and makes institutional information more accessible.

---

## ❗ 2. Problem Statement

College information is commonly distributed across:

- PDF documents
- Admission brochures
- Academic regulations
- Fee structures
- Department documents
- Placement reports
- Institutional notices

Students often need to search these documents manually to find information about:

- Admissions and eligibility
- Courses and departments
- Fee structures
- Faculty and leadership
- Placements and training
- Academic information
- Campus facilities and student activities

Traditional document-search methods can be time-consuming, particularly when students do not know which document contains the required information.

### Proposed Solution

CampusGPT uses Retrieval-Augmented Generation (RAG) to provide a conversational way to access college information.

When a student asks a question, the application retrieves relevant information from its document knowledge base and provides that information as context to a Large Language Model (LLM).

The LLM then generates a natural-language response based on the retrieved content.

---

## 🎯 3. Project Objectives

The main objective is to develop a document-grounded AI assistant for college-related queries.

Key objectives:

- Allow students to ask questions using natural language.
- Extract information from college PDF documents.
- Split extracted text into smaller searchable chunks.
- Generate vector embeddings using a Hugging Face embedding model.
- Store document embeddings in ChromaDB.
- Retrieve relevant information through semantic similarity search.
- Provide retrieved context to an LLM.
- Generate clear, conversational and context-grounded answers.
- Reduce manual effort when searching through college documents.

---

## 🧠 4. Core Idea

CampusGPT follows a Retrieval-Augmented Generation pipeline.

**College PDFs → Text Extraction → Chunking → Embeddings → ChromaDB → Similarity Search → Retrieved Context → Groq LLM → Final Answer**

The important idea is that the LLM receives relevant college information before generating its response, instead of relying only on its pre-trained knowledge.

---

## 🔄 5. Project Approach

### Step 1: Document Collection

College-related PDF documents are used as the knowledge source.

The knowledge base contains information about:

- College overview
- Departments and programmes
- Faculty and HODs
- Admission categories and fees
- Placements and academics
- Campus facilities and student life

### Step 2: PDF Text Extraction

PDF content is extracted using **PyMuPDF**.

The extracted text is converted into a format that can be processed by the RAG pipeline.

Document metadata such as source filename and page number is maintained to help identify where retrieved information originated.

### Step 3: Text Chunking

The extracted text is divided into smaller, manageable chunks using LangChain's `RecursiveCharacterTextSplitter`.

The implementation uses:

- Chunk size: 800 characters
- Chunk overlap: 150 characters

Chunk overlap preserves some shared context between neighboring chunks and helps reduce information loss at chunk boundaries.

### Step 4: Generate Embeddings

Each document chunk is converted into a numerical vector using the Hugging Face model:

**sentence-transformers/all-MiniLM-L6-v2**

An embedding represents the semantic meaning of the text in numerical form.

The same embedding model is used to convert user questions into vectors during retrieval.

### Step 5: Store Embeddings in ChromaDB

The generated document embeddings are stored in **ChromaDB**, a vector database.

ChromaDB maintains the document content, vector representations and associated metadata.

This makes it possible to search the college knowledge base based on semantic similarity.

### Step 6: Process User Query

When a student asks a question, the application receives the query through the Streamlit chat interface.

The question is converted into a vector using the same Hugging Face embedding model.

### Step 7: Semantic Similarity Search

The query vector is compared with the vectors stored in ChromaDB.

ChromaDB retrieves the most relevant document chunks based on vector similarity.

The number of retrieved chunks is controlled using the Top-K retrieval parameter.

### Step 8: Context Preparation

The retrieved chunks are combined into a context containing relevant college information.

The context is then combined with the original user question to construct the prompt.

### Step 9: LLM Answer Generation

The prompt is passed to a Large Language Model through the **Groq API**, using LangChain's `ChatGroq` integration.

The LLM interprets the retrieved information and generates a natural-language response.

The prompt instructions guide the model to:

- Explain information in simple English.
- Combine related information from retrieved chunks.
- Avoid directly copying PDF paragraphs.
- Preserve important facts and numbers.
- Avoid unsupported information.
- Clearly identify information that is unavailable.

### Step 10: Display Final Answer

The generated response is displayed through the Streamlit chat interface.

Users can also inspect the retrieved source documents and retrieval information.

---

## 🏗️ 6. System Architecture

### Knowledge Base Creation

```text
             COLLEGE PDF DOCUMENTS
                       |
                       v
              PDF Text Extraction
                   (PyMuPDF)
                       |
                       v
                  Text Cleaning
                       |
                       v
                    Chunking
              (Recursive Splitter)
                       |
                       v
             Hugging Face Embeddings
                (all-MiniLM-L6-v2)
                       |
                       v
                  ChromaDB
              Store Vectors and
                  Metadata
```

### Question Answering

```text
                  USER QUESTION
                       |
                       v
               Streamlit Chat UI
                       |
                       v
                 Query Embedding
                       |
                       v
               ChromaDB Similarity
                    Search
                       |
                       v
                Top-K Retrieved
                    Chunks
                       |
                       v
                Context Preparation
                       |
                       v
              Prompt Construction
                Context + Query
                       |
                       v
                  Groq API
                       |
                       v
                 LLM Response
                       |
                       v
                FINAL ANSWER
                       |
                       v
                Streamlit UI
```

---

## 🛠️ 7. Technology Stack

| Technology | Role |
|---|---|
| Python | Core application development |
| Streamlit | Interactive chat frontend |
| PyMuPDF | PDF text extraction |
| LangChain | RAG workflow and LLM orchestration |
| RecursiveCharacterTextSplitter | Document chunking |
| Hugging Face Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database and similarity retrieval |
| Groq API | LLM inference |
| ChatGroq | LangChain integration with Groq |
| NumPy / PyTorch | Supporting numerical and model operations |
| Hugging Face Spaces | Application deployment |

---

## 📂 8. Project Structure

```text
CampusGPT/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── 01_about_college.pdf
│   ├── 02_departments.pdf
│   ├── 03_faculty_and_hods.pdf
│   ├── 04_admission_categories_and_fees.pdf
│   ├── 05_placements_and_academics.pdf
│   └── 06_campus_sports_and_student_life.pdf
│
└── src/
    ├── __init__.py
    ├── config.py
    ├── pdf_loader.py
    ├── chunking.py
    ├── embeddings.py
    ├── vector_store.py
    ├── ingest.py
    ├── llm_client.py
    ├── prompts.py
    └── rag_pipeline.py
```

### Important Files

| File | Responsibility |
|---|---|
| `app.py` | Streamlit user interface and application flow |
| `config.py` | Application and model configuration |
| `pdf_loader.py` | Extracts text from PDF documents |
| `chunking.py` | Splits extracted text into chunks |
| `embeddings.py` | Generates Hugging Face embeddings |
| `vector_store.py` | Creates and loads the ChromaDB collection |
| `ingest.py` | Processes documents and builds the knowledge base |
| `llm_client.py` | Initializes the Groq language model |
| `prompts.py` | Defines instructions for answer generation |
| `rag_pipeline.py` | Handles retrieval, context preparation and answer generation |

---

## ⚙️ 9. How the System Works

CampusGPT operates in two major phases.

### Phase 1: Knowledge Base Creation

This phase processes the college documents and prepares them for semantic search.

```text
College PDFs
     |
     v
PDF Text Extraction
     |
     v
Text Chunking
     |
     v
Hugging Face Embeddings
     |
     v
ChromaDB Vector Storage
```

The documents are converted into smaller text chunks, transformed into vector embeddings and stored in ChromaDB.

### Phase 2: Question Answering

This phase retrieves relevant information and generates an answer.

```text
Student Question
       |
       v
Query Embedding
       |
       v
ChromaDB Similarity Search
       |
       v
Top-K Relevant Chunks
       |
       v
Context Preparation
       |
       v
Prompt Construction
       |
       v
Groq LLM
       |
       v
Final Answer
```

This approach enables the application to answer questions using information retrieved from the college knowledge base.

---

## 🚀 10. Live Demo

Experience CampusGPT through the deployed application.

**Live Demo:** [Try CampusGPT](https://huggingface.co/spaces/ambika6/RAG_PROJECT_COLLEGE)
### Features Available

- 💬 Ask college-related questions in natural language.
- 📄 Retrieve information from college PDF documents.
- 🔎 Perform semantic similarity search.
- 🤖 Generate contextual AI-powered responses.
- 📚 View retrieved source documents.
- ⚙️ Explore the technology stack and RAG workflow.

---

## 🚧 11. Challenges and Solutions

### Challenge 1: Retrieving Relevant Information

Initially, some questions returned partially relevant chunks that did not contain all the information needed to answer the question.

**Solution:**

- Optimized chunk size and overlap.
- Used semantic similarity search.
- Tuned the Top-K retrieval parameter.
- Used Hugging Face sentence embeddings.
- Stored document content and metadata in ChromaDB.

### Challenge 2: Generating Understandable Answers

Retrieved document content can contain technical terms, short statements and tabular information. Directly passing this content to an LLM may result in answers that are difficult for students to understand.

**Solution:**

- Improved prompt instructions.
- Encouraged natural-language explanations.
- Instructed the model to combine related information.
- Guided the model to preserve important facts and numbers.
- Added instructions to avoid unsupported information.

### Challenge 3: Maintaining Answer Reliability

An LLM may generate information that is not supported by the retrieved documents.

**Solution:**

- Grounded answer generation in retrieved context.
- Instructed the model not to invent missing information.
- Added guidance for handling conflicting or unavailable information.

---

## 📊 12. Results

CampusGPT provides a functional conversational interface for accessing college information.

The application can:

- Accept college-related questions in natural language.
- Extract and process PDF documents.
- Generate document embeddings.
- Store vectors in ChromaDB.
- Retrieve relevant chunks using semantic similarity search.
- Pass retrieved context to a Groq-powered LLM.
- Generate understandable, context-grounded responses.
- Display retrieved source information.

The project demonstrates an end-to-end implementation of a document-based RAG application.

---

## 💡 13. Key Learnings

Through this project, I gained practical experience in:

- Retrieval-Augmented Generation (RAG)
- PDF text extraction
- Document preprocessing and chunking
- Text embeddings
- Hugging Face Sentence Transformers
- Vector databases
- ChromaDB
- Semantic similarity search
- LangChain
- Large Language Models
- Prompt engineering
- Groq API integration
- Streamlit application development
- Document-grounded answer generation
- Application deployment using Hugging Face Spaces

---

## 🔮 14. Future Enhancements

### 🌐 Multilingual Support

Enable students to ask questions in multiple Indian languages.

### 🎤 Voice Assistant

Add speech-to-text and text-to-speech functionality for voice-based interaction.

### 📱 Mobile Application

Develop a mobile application to make college information accessible on smartphones.

### 🔐 Student Authentication

Introduce authentication for personalized student services.

### 🔔 Notification System

Provide important announcements, academic deadlines and admission reminders.

### 📚 Expanded Knowledge Base

Integrate additional verified college documents and regularly updated institutional information.

### ☁️ Scalable Deployment

Improve deployment infrastructure and database persistence to support larger document collections and more users.

---

## 🎯 15. Conclusion

CampusGPT demonstrates how Retrieval-Augmented Generation can be used to develop a practical college information assistant.

The system combines PDF processing, document chunking, Hugging Face embeddings, ChromaDB-based semantic retrieval, LangChain and Groq-powered LLM generation.

By retrieving relevant information before generating a response, CampusGPT provides students with a conversational way to understand institutional information without manually searching through multiple documents.

The project provided practical experience in developing an end-to-end RAG application, from document ingestion and vector storage to semantic retrieval and natural-language answer generation.

---

## 👨‍💻 Developer

### Ambika Ramireddy

**B.Tech – Computer Science and Engineering (Data Science)**

