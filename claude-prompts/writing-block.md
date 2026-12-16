# MASTER PROMPT: BUILD NAIVE RAG APPLICATION

Act as a Senior Full Stack Developer and AI Engineer.

I want to develop a complete **Naive RAG (Retrieval-Augmented Generation) Application** from scratch.

Build a working, end-to-end application with a clean architecture, beginner-friendly code, and a modern, responsive user interface.

## 1. Project Details

**Application Name:** vibe-naive

**Parent Directory:** RAGS

**Project Location:**
`RAGS/vibe-naive/`

### Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React.js |
| Backend | Python FastAPI |
| Vector Database | ChromaDB |
| PDF Processing | PyPDF |
| Text Splitting | LangChain Text Splitters |
| Embeddings | Sentence Transformers |
| LLM | Ollama (local LLM) |
| Communication | REST APIs |

Use simple and stable libraries. Avoid unnecessary frameworks and dependencies.

## 2. Project Directory Structure

Create the following structure:

RAGS/
└── vibe-naive/
    ├── frontend/
    │   ├── src/
    │   │   ├── components/
    │   │   ├── pages/
    │   │   ├── services/
    │   │   ├── styles/
    │   │   ├── App.jsx
    │   │   └── main.jsx
    │   ├── public/
    │   └── package.json
    │
    ├── backend/
    │   ├── app/
    │   │   ├── main.py
    │   │   ├── config.py
    │   │   ├── routes/
    │   │   │   ├── upload.py
    │   │   │   └── chat.py
    │   │   ├── services/
    │   │   │   ├── pdf_processor.py
    │   │   │   ├── text_splitter.py
    │   │   │   ├── embedding_service.py
    │   │   │   ├── vector_store.py
    │   │   │   └── rag_pipeline.py
    │   │   └── schemas/
    │   ├── data/
    │   │   └── sample_docs/
    │   ├── chroma_db/
    │   ├── requirements.txt
    │   └── .env.example
    │
    ├── README.md
    └── .gitignore

Keep the architecture simple. Do not create unnecessary files or abstractions.

## 3. Frontend Requirements (React.js)

Develop a premium-looking, modern AI chatbot interface.

### Design Requirements

- Responsive design for desktop, tablet and mobile.
- Modern AI application dashboard.
- Stylish sidebar navigation.
- Clean typography.
- Attractive cards and buttons.
- Smooth transitions and hover effects.
- Professional color palette.
- Proper loading indicators.
- Toast notifications.
- Empty states and error states.
- Consistent spacing and alignment.

### Main UI Sections

**A. Dashboard**

Display:
- Application name: vibe-naive
- Total uploaded documents.
- Total indexed chunks.
- Vector database status.
- Chat availability status.

**B. Document Upload**

Implement:
- Drag-and-drop PDF upload.
- Browse files option.
- PDF filename display.
- File size display.
- Upload progress indicator.
- Processing status.
- Successful indexing confirmation.
- Uploaded documents list.

Allow users to upload multiple PDF documents.

**C. AI Chat Interface**

Implement:
- Chat input area.
- Send button.
- User messages.
- AI responses.
- Loading animation.
- Conversation history.
- Clear conversation option.
- Source document information.

Display the retrieved context or source references used to generate each answer.

**D. Document Management**

Display:
- Uploaded PDF documents.
- Document name.
- Upload status.
- Number of chunks.
- Delete document option.

When a document is deleted, remove its corresponding vectors from ChromaDB as well.

## 4. Backend Requirements (FastAPI)

Create REST APIs with proper request validation and error handling.

### API 1: Upload PDF

Endpoint:

`POST /api/documents/upload`

Responsibilities:
1. Accept PDF files.
2. Validate file type.
3. Extract text from PDF.
4. Split text into chunks.
5. Generate embeddings.
6. Store chunks and embeddings in ChromaDB.
7. Return document information.

### API 2: List Documents

`GET /api/documents`

Return all uploaded document information.

### API 3: Delete Document

`DELETE /api/documents/{document_id}`

Delete the document and its associated vectors.

### API 4: Chat

`POST /api/chat`

Accept a user question.

Process:
1. Convert the question into an embedding.
2. Search ChromaDB for similar chunks.
3. Retrieve the top 3 relevant chunks.
4. Construct a prompt using the retrieved context.
5. Send the prompt to Ollama.
6. Generate the answer.
7. Return the answer and source references.

### API 5: Health Check

`GET /api/health`

Return:
- FastAPI status.
- ChromaDB connection status.
- Ollama connection status.

## 5. Naive RAG Pipeline

Implement the following exact workflow.

### Document Ingestion

PDF Upload
    ↓
PDF Text Extraction
    ↓
Text Chunking
    ↓
Embedding Generation
    ↓
Store Embeddings in ChromaDB

### Question Answering

User Question
    ↓
Question Embedding
    ↓
Similarity Search in ChromaDB
    ↓
Retrieve Top 3 Chunks
    ↓
Construct Prompt
    ↓
Send to Ollama
    ↓
Generate Answer
    ↓
Display Answer in React UI

This must be a genuine Naive RAG implementation.

Do not implement:
- Agentic RAG
- Graph RAG
- Hybrid Search
- Reranking
- Query Expansion
- Advanced Retrieval
- Multi-agent workflows

Keep the implementation limited to Naive RAG.

## 6. Embedding Model and LLM

Use:

**Embedding Model:** sentence-transformers/all-MiniLM-L6-v2

**LLM:** Ollama with llama3.2

Make model names configurable through environment variables.

Important:
- Use the same embedding model for document chunks and user queries.
- Do not hardcode API keys.
- Handle Ollama connection failures gracefully.
- Explain how to download and run the Ollama model.

## 7. Sample PDF Requirement

Create a sample PDF document from your end.

Save it inside:

`backend/data/sample_docs/sample_rag_knowledge.pdf`

The sample PDF should contain beginner-friendly technical content covering:

1. Introduction to Artificial Intelligence.
2. Introduction to Large Language Models.
3. What is Retrieval-Augmented Generation?
4. What is Naive RAG?
5. RAG architecture.
6. Document ingestion.
7. Text chunking.
8. Embeddings.
9. Vector databases.
10. Similarity search.
11. Context retrieval.
12. Advantages and limitations of Naive RAG.

Requirements:
- Generate a real, readable PDF file.
- Include meaningful paragraphs and headings.
- Include sufficient content for testing retrieval.
- Make it available in the application's sample documents section.
- Provide a button in the frontend to upload this sample PDF into the application.
- The sample PDF must go through the same ingestion pipeline as any user-uploaded PDF.

Do not merely create a text file and rename it to PDF.

## 8. Naive RAG Prompt Engineering

Use a simple grounded prompt.

Rules:
- Answer using only the retrieved context.
- If the answer is unavailable in the context, explicitly say that the information is not available in the uploaded documents.
- Do not hallucinate.
- Keep answers simple and understandable.
- Do not introduce unrelated information.

## 9. Coding Standards

This is extremely important.

I want beginner-friendly code that I can teach to students.

Follow these rules:

1. Keep every function small and understandable.
2. Use meaningful variable names.
3. Avoid unnecessary classes.
4. Avoid unnecessary design patterns.
5. Avoid unnecessary abstraction.
6. Avoid redundant code.
7. Add comments only where genuinely required.
8. Keep frontend and backend responsibilities separate.
9. Handle errors properly.
10. Follow consistent naming conventions.

Do not introduce unnecessary snippets, libraries, files, or features.

Do not overengineer the application.

## 10. Execution Instructions

Develop the application step by step.

Follow this implementation order:

Phase 1: Project setup and directory structure.

Phase 2: FastAPI backend setup.

Phase 3: PDF extraction and text chunking.

Phase 4: Embedding generation and ChromaDB integration.

Phase 5: Naive RAG retrieval and Ollama integration.

Phase 6: React frontend development.

Phase 7: Connect React with FastAPI.

Phase 8: Generate sample PDF and test document upload.

Phase 9: End-to-end application testing.

Phase 10: Documentation and final verification.

After each phase:
- Explain what was implemented.
- List the files created or modified.
- Explain important code briefly.
- Provide exact terminal commands to execute.
- Test the implementation before proceeding.

Do not generate the entire application in one huge response.

Work directly inside `RAGS/vibe-naive/`.

Do not overwrite existing files without checking their contents first.

## 11. README Documentation

Create a README containing:

- Project introduction.
- Architecture explanation.
- Technology stack.
- Folder structure.
- Prerequisites.
- Python environment setup.
- Backend installation commands.
- Frontend installation commands.
- Ollama installation and model download.
- How to start ChromaDB-backed application.
- How to upload the sample PDF.
- How to ask questions.
- API endpoint documentation.
- Troubleshooting.

Include exact commands that work on macOS.

## 12. Final Testing

Verify the following:

1. React frontend starts successfully.
2. FastAPI backend starts successfully.
3. ChromaDB persists data locally.
4. Sample PDF is generated correctly.
5. PDF uploads successfully.
6. PDF text extraction works.
7. Text chunking works.
8. Embeddings are generated.
9. Vectors are stored in ChromaDB.
10. Similarity search returns relevant chunks.
11. Ollama generates grounded responses.
12. Source references are displayed in the UI.
13. Deleting documents removes their vectors.
14. UI works on desktop and mobile.

Fix errors before declaring the application complete.

## 13. Final Deliverables

At the end, I expect:

- Complete ReactJS frontend.
- Complete FastAPI backend.
- Working ChromaDB integration.
- Working Naive RAG pipeline.
- Ollama integration.
- Generated sample PDF.
- Responsive and stylish UI.
- README documentation.
- Successful end-to-end testing.

**MOST IMPORTANT INSTRUCTIONS**

Build a real working application, not a demo UI.

Prioritize simplicity, correctness, readability and functionality.

Do not add unnecessary features.

Do not skip any implementation phase.

Start by inspecting the current directory and creating the project under:

`RAGS/vibe-naive/`

Begin with Phase 1 only. After completing and testing Phase 1, explain the result and wait for my confirmation before proceeding to Phase 2.