# 🚀 Advanced Multi-Source RAG System

An advanced Enterprise Knowledge Base powered by Google Gemini, utilizing a robust Retrieval-Augmented Generation (RAG) architecture. This application enables users to upload PDF or CSV documents, processing and indexing them for context-aware question answering. Additionally, it offers a hybrid search capability, allowing users to toggle a "Web Search" mode that fetches real-time summaries exclusively from Wikipedia, bypassing local documents.

## 📖 About the Project
This project serves as an intelligent conversational assistant integrated with real-time and local document knowledge extraction. It solves the challenge of scattered enterprise knowledge by aggregating insights from uploaded files and fetching external context from Wikipedia when necessary.

Features:
- **Local Document RAG:** Upload PDFs and CSVs, which are then chunked and indexed.
- **Hybrid Web Search:** Toggle Wikipedia Web Search to directly fetch and summarize information from the internet.
- **Context-Aware Generation:** Generates accurate responses with explicit citations indicating the source document and page number or Wikipedia.
- **Gemini Powered:** Leverages Gemini (e.g. `gemini-flash-latest` and `gemini-embedding-001`) via a direct REST API client for text generation and embeddings.

## 🔄 Flow
1. **Configuration:** The user inputs their `GEMINI_API_KEY` securely via the sidebar or sets it as an environment variable.
2. **Ingestion & Indexing (Local Docs Mode):**
   - The user uploads multiple PDF or CSV documents.
   - Using `IngestionManager`, files are accurately parsed and chunked.
   - `IndexingManager` creates a Vector Index and a Sentence Window Index powered by Gemini embeddings.
3. **Retrieval & Generation:**
   - **Local Docs Mode:** When a question is asked, `RetrievalManager` retrieves and reranks the most relevant context nodes from the local indices.
   - **Web Search Mode:** Alternatively, if the Web Search toggle is on, `WikipediaManager` retrieves a relevant summary from Wikipedia, creating mock nodes.
   - `GenerationManager` constructs an augmented prompt with these context nodes and passes it to the `GeminiClient` to generate an answer with inline citations.

## ⚙️ Environment Setup

1. **Clone the repository** (or navigate to the project directory).
2. **Create and activate a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or venv\Scripts\activate on Windows
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory and add your Google Gemini API key:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```
   *(Alternatively, you can provide the API key directly in the application's sidebar configuration).*

5. **Run the Application:**
   ```bash
   streamlit run app.py
   ```

## 🛠 Technology Used
- **Frontend Framework:** [Streamlit](https://streamlit.io/)
- **Core Language:** Python 3
- **LLM / Embeddings Provider:** Google Gemini API (Direct REST API logic implemented via `requests`)
- **Document Ingestion:** `pypdf` (for PDF processing), built-in `csv` parser
- **Web Scraping / Search:** `DuckDuckGo-search` / `Wikipedia` integrations via `beautifulsoup4`
- **Vector Operations:** `numpy` for localized in-memory vector index similarity calculations.
- **Environment Management:** `python-dotenv`
