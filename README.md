# 🎥 AI Video Assistant

An AI-powered application that transforms video and audio content into searchable, interactive knowledge. It automatically extracts audio, generates transcripts, summarizes content, and allows users to ask questions about the video using Retrieval-Augmented Generation (RAG).

## 🚀 Overview

AI Video Assistant combines speech-to-text technology, Large Language Models (LLMs), and RAG to make video content easier to understand and explore.

Users can process video or audio content, generate transcripts in English and Hinglish, obtain AI-powered summaries, and interact with the content through a conversational question-answering interface.

## ✨ Key Features

- **Audio Extraction:** Extracts audio from video sources using yt-dlp and FFmpeg.
- **Audio Processing:** Converts and chunks audio using FFmpeg and Pydub.
- **Speech-to-Text:** Integrates OpenAI Whisper and Sarvam AI for transcription.
- **Multilingual Transcription:** Supports English and Hinglish transcription workflows.
- **AI Summarization:** Uses Groq-powered LLMs to generate concise summaries.
- **Content Analysis:** Extracts important information and insights from transcripts.
- **RAG-Based Question Answering:** Retrieves relevant transcript chunks to provide context-aware answers.
- **Vector Database:** Uses ChromaDB to store and retrieve document embeddings.
- **Interactive Interface:** Provides a Streamlit interface for transcript analysis and conversational interaction.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Groq |
| LLM Framework | LangChain |
| Speech-to-Text | OpenAI Whisper, Sarvam AI |
| RAG | Retrieval-Augmented Generation |
| Embeddings | Hugging Face |
| Vector Database | ChromaDB |
| Audio Processing | FFmpeg, Pydub |
| Video/Audio Extraction | yt-dlp |

## ⚙️ Application Workflow

1. **Input:** Provide a supported video or audio source.
2. **Audio Extraction:** Extract audio from the video using yt-dlp and FFmpeg.
3. **Audio Processing:** Convert and divide audio into manageable chunks.
4. **Transcription:** Generate text transcripts using Whisper or Sarvam AI.
5. **Text Processing:** Prepare transcript content for summarization and retrieval.
6. **Vector Embeddings:** Generate embeddings and store transcript chunks in ChromaDB.
7. **AI Processing:** Use LangChain and Groq LLMs for summarization and content analysis.
8. **Question Answering:** Retrieve relevant transcript chunks and generate context-aware answers using RAG.
9. **Output:** Display transcripts, summaries, insights, and answers through Streamlit.

## 🏗️ System Architecture

```text
       Video / Audio Input
               |
               v
       Audio Extraction
       (yt-dlp / FFmpeg)
               |
               v
        Audio Processing
          (Pydub)
               |
               v
        Speech-to-Text
      (Whisper / Sarvam AI)
               |
               v
         Transcript Text
               |
        +------+------+
        |             |
        v             v
    Summarization   Text Chunking
        |             |
        v             v
     Groq LLM     Hugging Face
                   Embeddings
                       |
                       v
                    ChromaDB
                       |
                       v
                 RAG Retrieval
                       |
                       v
                    Groq LLM
                       |
                       v
              Context-Aware Answers

             Streamlit Interface
```

## 📦 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-video-assistant.git
cd ai-video-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using the environment variables required by your application.

Example:

```env
GROQ_API_KEY=your_groq_api_key
SARVAM_API_KEY=your_sarvam_api_key
```

Add any other required credentials based on your implementation.

**Important:** Never upload API keys or your actual `.env` file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Replace `app.py` with your actual Streamlit entry-point filename if it is different.

## 📸 Screenshots

Add your application screenshots here:

![GenAI Cold Email Generator](App%20ss.png)

## 🔮 Future Improvements

- Support for additional languages.
- Improved transcription accuracy and processing speed.
- Export transcripts and summaries into downloadable formats.
- Enhanced conversational memory for follow-up questions.
- Support for additional video platforms and file formats.

## 👨‍💻 Contributors

**Team Project — 2 Members**

Built using Python, LangChain, Groq LLMs, RAG, Whisper, and Sarvam AI.

---
