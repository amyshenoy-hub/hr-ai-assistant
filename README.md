
# Northstar HR Assistant
### An AI-Powered HR Operations Assistant

Northstar HR Assistant is a Python-based prototype that helps employees find answers to common HR policy questions using a fictional company's policy knowledge base.

It combines keyword-based information retrieval with a locally hosted Large Language Model (LLM) to generate policy-grounded responses and display their sources.

## Project Preview

**Use case:** An employee asks a question about annual leave, remote work, working hours, onboarding, or workplace conduct.

**Outcome:** The application retrieves relevant policy sections and uses a local AI model to generate an answer based on those sections.

## Features

- Interactive HR chatbot built with Streamlit.
- Five fictional HR policy documents.
- Keyword-based policy retrieval and relevance scoring.
- Query expansion for selected HR topics.
- AI-generated answers using Llama 3.2 (3B).
- Source references displayed alongside answers.
- Local model execution through Ollama.
- Conversation history within the application session.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and retrieval |
| Streamlit | User interface |
| Ollama | Local LLM runtime |
| Llama 3.2 (3B) | AI response generation |
| Markdown | HR policy knowledge base |

## How It Works

1. Employee submits an HR-related question.
2. Python searches the policy knowledge base.
3. Relevant sections are ranked using keyword matching and query expansion.
4. The retrieved sections are passed to the local Llama model.
5. The model generates an answer grounded in the supplied policy content.
6. The answer and supporting sources appear in the Streamlit interface.

This is a lightweight Retrieval-Augmented Generation (RAG) prototype. Retrieval currently uses keyword matching rather than embeddings or vector search.

## Project Structure

```text
hr-ai-assistant/
│
├── app/
│   ├── app.py
│   ├── knowledge_base.py
│   ├── test_knowledge_base.py
│   └── test_ollama.py
│
├── policies/
│   ├── 01_leave_and_time_off.md
│   ├── 02_working_hours_and_attendance.md
│   ├── 03_remote_work_and_flexible_work.md
│   ├── 04_onboarding_and_probation.md
│   └── 05_code_of_conduct_and_escalation.md
│
├── documentation/
│   └── Technical_Documentation.md
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Ollama
- Git (optional, for cloning the repository)

### 1. Clone the repository

```bash
git clone https://github.com/amyshenoy-hub/hr-ai-assistant.git
cd hr-ai-assistant
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Install and download the local model

Install Ollama from https://ollama.com/

Then run:

```powershell
ollama pull llama3.2:3b
```

### 5. Launch the application

Make sure Ollama is running, then execute:

```powershell
python -m streamlit run app/app.py
```

The application should open in your browser at:

```text
http://localhost:8501
```

## Testing

The project includes scripts for testing policy retrieval and local model connectivity.

Run the retrieval tests:

```powershell
python app/test_knowledge_base.py
```

Run the Ollama connectivity test:

```powershell
python app/test_ollama.py
```

## Limitations

- Retrieval is based on keywords and predefined query expansions.
- The system does not currently use vector embeddings or semantic search.
- Response quality depends on the policy sections retrieved.
- The local LLM may generate incomplete or inaccurate answers.
- The prototype does not integrate with an HRIS, payroll platform, or employee database.

## Future Enhancements

- Embedding-based semantic retrieval.
- Vector database integration.
- Policy document upload and update functionality.
- More comprehensive retrieval and answer evaluation.
- Role-based access controls.
- Integration with enterprise HR systems.

## Privacy and Disclaimer

The application runs its language model locally through Ollama and does not require a paid OpenAI API.

Northstar Digital and all associated HR policies are fictional and created solely for portfolio demonstration purposes. This prototype is not a production HR system and does not provide legal or employment advice.
