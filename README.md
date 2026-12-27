# YouTube RAG Chatbot

An AI-powered YouTube Video Question Answering System built using **LangChain, Google Gemini, and ChromaDB**. The application fetches YouTube video transcripts, processes them into smaller chunks, generates vector embeddings, and retrieves relevant information to answer user queries using a Retrieval-Augmented Generation (RAG) pipeline.

## Overview

The YouTube RAG Chatbot allows users to interact with YouTube video content through natural language questions instead of manually watching or searching through lengthy videos.

Users provide a YouTube Video ID, and the system fetches the available transcript, processes the content, and stores its vector representations in ChromaDB. When a user asks a question, the retriever searches for relevant transcript chunks and passes the retrieved context to Google Gemini to generate a context-aware response.

## Features

- **YouTube Transcript Extraction:** Fetches available video transcripts using the YouTube Transcript API.
- **Text Chunking:** Splits lengthy transcripts into smaller chunks using RecursiveCharacterTextSplitter.
- **Text Embeddings:** Converts transcript chunks into vector embeddings using Google's Gemini Embedding model.
- **Vector Database:** Stores and manages embeddings using ChromaDB.
- **Semantic Retrieval:** Retrieves relevant transcript chunks based on the user's query.
- **Context-Aware Responses:** Uses Google Gemini to generate answers based on retrieved transcript content.
- **Hallucination Control:** Instructs the model to acknowledge when the requested information is not available in the retrieved context.
- **LCEL Pipeline:** Connects prompt templates, the language model, and output parser using LangChain Expression Language.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM application development |
| Google Gemini | AI-powered answer generation |
| Gemini Embedding | Text vectorization |
| ChromaDB | Vector storage and retrieval |
| YouTube Transcript API | Transcript extraction |
| RecursiveCharacterTextSplitter | Transcript chunking |
| Python Dotenv | Environment variable management |

## Architecture

```text
YouTube Video ID
       |
       v
YouTube Transcript API
       |
       v
Transcript Extraction
       |
       v
Recursive Character Text Splitter
       |
       v
Text Chunks
       |
       v
Gemini Embedding Model
       |
       v
ChromaDB Vector Store
       |
       v
User Query
       |
       v
Semantic Retrieval
       |
       v
Relevant Context + User Query
       |
       v
ChatPromptTemplate
       |
       v
Google Gemini LLM
       |
       v
StrOutputParser
       |
       v
Context-Aware Answer
```

## Project Structure

```text
youtube-rag-chatbot/
│
├── youtube_chatbot_indexing.py
├── yt_txt_chunking.py
├── embedding_vector_store.py
├── retrieval_yt.py
├── yt_main.py
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/anadimehta09/youtube_transcript_chatbot.git
cd youtube_transcript_chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install langchain langchain-core langchain-google-genai langchain-chroma langchain-text-splitters youtube-transcript-api python-dotenv
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Security:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the Application

```bash
python yt_main.py
```

Enter an 11-character YouTube Video ID when prompted, then ask questions about the video's transcript.

## How It Works

1. The application accepts a YouTube Video ID.
2. It fetches the available transcript using YouTube Transcript API.
3. The transcript is divided into smaller chunks using RecursiveCharacterTextSplitter.
4. Gemini Embedding converts the chunks into numerical vectors.
5. ChromaDB stores the vectors and associated text.
6. The retriever performs semantic similarity search for the user's question.
7. Retrieved context and the user query are passed to Google Gemini.
8. StrOutputParser extracts the final response as plain text.

## Example Usage

```text
Enter the 11 character of yt video id: TjPPIf-M6KE

Enter the question you want to search: launching of chatgpt

Answer:
- Leadership was initially hesitant about launching ChatGPT.
- Sam Altman supported launching despite the concerns.
- The decision was influenced by the YC philosophy of launching early.
- Early retention was low, but some users strongly valued the product.
```

*Example output based on a processed interview transcript.*

## Future Improvements

- Support indexing and querying multiple YouTube videos.
- Add conversational memory for follow-up questions.
- Implement metadata filtering using video IDs.
- Display video titles and relevant transcript timestamps.
- Build a web interface using Streamlit or React.
- Add robust error handling, retries, and API rate-limit management.
- Deploy the application using FastAPI and a cloud platform.

## Author

**Anadi Mehta**

GitHub: [@anadimehta09](https://github.com/anadimehta09)

---

*Built to explore Retrieval-Augmented Generation (RAG), semantic search, vector databases, and LLM-powered applications.*