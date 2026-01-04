Personal RAG Chatbot for Oluwaseyi

OVERVIEW
This project implements a Retrieval-Augmented Generation (RAG) chatbot designed to answer questions strictly about Oluwaseyi using information stored in personal PDF documents. The system combines document retrieval, semantic search, and conversational memory to provide accurate, context-aware responses while preventing hallucinations.

PROBLEM BEING SOLVED
Personal documents such as CVs, transcripts, and research papers are often static and difficult to query conversationally.
This project solves that problem by:
-Turning personal PDFs into a searchable knowledge base
-Enabling natural language questions
-Ensuring responses are grounded only in provided documents
-Declining unrelated or unsupported questions
-The result is a trustworthy personal AI assistant.

DOCUMENTS USED
PDF files stored in the ./documents/ directory loaded using PyPDFLoader via DirectoryLoader

WHY PDFs?
-Common format for academic and professional records
-Preserve authoritative, structured information
-Ideal for personal knowledge bases where accuracy matters
-Each PDF is split into overlapping text chunks, embedded using OpenAI embeddings, and stored in a persistent vector database.

HOW THE SYSTEM WORKS
-PDFs are loaded from the documents folder
-Text is split into chunks (400 characters with overlap)
-Chunks are embedded using text-embedding-3-small
-Embeddings are stored in a persistent Chroma vector database

USER QUESTIONS ARE:
-Contextualized using chat history
-Matched to relevant document chunks
-Answered strictly from retrieved context
-Conversation history is maintained for follow-up questions

HOW TO RUN THE SYSTEM:
-Prerequisites
-Python 3.9+
-OpenAI API key
-Installation
-pip install langchain langchain-community langchain-openai chromadb python-dotenv pypdf

ENVIRONMENT SETUP
Create a .env file:
OPENAI_API_KEY=your_api_key_here

USAGE
Add PDF files to: ./documents/



Run the application:
python main.py




Start asking questions in the terminal
Type exit to quit.

The vector database is created once and reused on subsequent runs.

EXAMPLE INTERACTIONS
Valid Question
You: What is Oluwaseyi’s academic background?
AI: Oluwaseyi holds a degree in Industrial Chemistry, as stated in the documents.

CONTEXT-AWARE FOLLOW-UP
You: What about his research experience?
AI: Oluwaseyi has research experience in bioinformatics and in-silico toxicological analysis.

UNRELATED QUESTION
You: Who is the president of Nigeria?
AI: I’m sorry, I can only answer questions about Oluwaseyi.

MISSING INFORMATION
You: What is Oluwaseyi’s favorite food?
AI: I don’t have that information in the provided documents.

WHAT I LEARNED
How to design and implement a RAG pipeline
Persistent vector storage with Chroma
Preventing hallucinations using strict system prompts
Managing conversational memory efficiently
Building context-aware retrievers for follow-up questions
Structuring AI systems beyond simple LLM calls

FUTURE IMPROVEMENTS
Introduce a web UI (React / Next.js)
Support multiple user profiles
Add structured outputs for API integration
Improve scalability with managed vector databases