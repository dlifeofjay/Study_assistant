 ICAN Financial Management Tutor (AI Chatbot)

An AI-powered interactive tutor designed to help students prepare for the ICAN Financial Management exam.
The chatbot answers questions from the official ICAN Financial Management study pack, explains complex topics step by step, and provides summaries to reinforce learning.

Built with Flask, LangChain, FAISS, and OpenAI GPT models.

 Features

 Chat with the study pack – Ask questions on any chapter and receive detailed, easy-to-understand explanations.

 Context-aware answers – The bot retrieves relevant sections from the official ICAN study pack before answering.

 Memory-enabled conversations – Keeps track of chat history for continuity.

 Structured explanations – Breaks down topics, provides examples, and summarizes key points.

 Lightweight web app – Simple Flask frontend for fast interaction.

 Tech Stack

Backend: Python, Flask

LLM Integration: OpenAI GPT (via LangChain)

Vector Database: FAISS (for document retrieval)

Frontend: HTML, CSS, JavaScript (chat-style interface)

Environment: .env for API keys

 Project Structure
ican-financial-tutor/
│
├── app.py                # Flask app entry point
├── ican_fm.py            # Core LangChain pipeline (retriever + QA chain)
├── faiss_index/          # Vector DB (created after indexing study pack)
├── templates/
│   └── index.html        # Chatbot frontend UI
├── static/
│   └── style.css         # Optional styling (for chat UI)
├── requirements.txt      # Python dependencies
├── .env                  # API keys (not committed to git)
└── README.md             # Documentation

 Installation
1. Clone the repository
git clone https://github.com/yourusername/ican-financial-tutor.git
cd ican-financial-tutor

2. Create a virtual environment
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows

3. Install dependencies
pip install -r requirements.txt

4. Set up environment variables

Create a .env file in the root directory with:

OPENAI_API_KEY=your_openai_api_key

 Usage
1. Preprocess the Study Pack

Before running the app, you need to load and index the ICAN Financial Management study pack into FAISS.

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter

loader = PyPDFLoader("ICAN_FM_StudyPack.pdf")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=1500, chunk_overlap=200)
chunks = splitter.split_documents(docs)

embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(chunks, embeddings)
vectorstore.save_local("faiss_index")


This creates a local FAISS index (faiss_index/).

2. Run the Flask App
python app.py


Go to:
 http://127.0.0.1:5000

You’ll see a chatbot interface where you can type your questions.

 Example Queries

“What is in Chapter 2 of Financial Management?”

“Explain the Baumol and Miller-Orr cash models with examples.”

“What are the challenges of the Just-in-Time (JIT) system?”

The tutor responds with step-by-step teaching explanations.

 Roadmap

 Improve UI (chat bubbles, timestamps, better formatting)

 Add voice support (speech-to-text + text-to-speech)

 Support for handwritten answer evaluation via OCR

 Subscription model (for monetization)

 Contributing

Contributions are welcome! Please fork the repo, make your changes, and submit a pull request.
