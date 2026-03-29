# 🎬 Netty AI — Netflix Intelligence Assistant (Groq Free API)

A production-grade Netflix AI chatbot built with a clean **RAG (Retrieval-Augmented Generation)**
architecture using **LLaMA 3.3 70B on Groq (FREE)** and **Streamlit**. Zero disk storage — all context lives in Python memory.

> ✅ **No paid subscription needed** — Groq offers a generous free tier.
> Get your free API key at: **https://console.groq.com**

---

## 📁 Project Structure

```
netflix-ai-groq/
├── app.py                        # 🚀 Streamlit entry point
├── requirements.txt              # Python dependencies
├── README.md
│
├── llm/
│   ├── groq_client.py            # Groq API calls (FREE LLaMA 3.3 70B)
│   └── prompts.py                # System prompts & prompt builders
│
├── rag/
│   ├── rag_store.py              # In-memory sliding window document store
│   └── rag_pipeline.py           # Orchestrates Retrieve→Store→Augment→Generate
│
├── data/
│   └── netflix_data.py           # Suggestions, categories, UI copy
│
└── ui/
    ├── styles.css                # Netflix dark theme CSS
    └── components.py             # Reusable Streamlit components
```

---

## 🚀 Getting Started

### 1. Get a FREE Groq API Key
- Go to **https://console.groq.com**
- Sign up (free, no credit card needed)
- Go to **API Keys** → **Create API Key**
- Copy your key (starts with `gsk_...`)

### 2. Unzip & enter the folder
```bash
unzip netflix-ai-groq.zip
cd netflix-ai-groq
```

### 3. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the app
```bash
streamlit run app.py
```

### 6. Enter your Groq API key in the sidebar
Paste your `gsk_...` key and start chatting!

---

## 🤖 Model Used

| Setting | Value |
|---|---|
| **Provider** | Groq |
| **Model** | `llama-3.3-70b-versatile` |
| **Cost** | FREE (Groq free tier) |
| **Speed** | Very fast (Groq's hardware accelerator) |

---

## 📦 Tech Stack

| Layer | Technology |
|---|---|
| **LLM** | LLaMA 3.3 70B via Groq API (Free) |
| **RAG Store** | Pure Python in-memory sliding window |
| **Backend** | Python 3.10+ |
| **Frontend** | Streamlit 1.35+ |
| **HTTP** | requests library |
| **Disk Storage** | 0 bytes |
