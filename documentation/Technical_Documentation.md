
# Northstar HR Assistant — Technical Documentation

## 1. Project Overview

Northstar HR Assistant is a prototype AI-powered HR operations assistant. It allows employees to ask questions about fictional company HR policies and receive answers grounded in the relevant policy documents.

The project demonstrates how Python, information retrieval, and a locally hosted Large Language Model (LLM) can be combined to support HR policy queries.

## 2. Technology Stack

- Python — application logic and information retrieval
- Streamlit — interactive web interface
- Ollama — local LLM runtime
- Llama 3.2 (3B) — language model used to generate responses
- Markdown — HR policy knowledge base

## 3. System Architecture

The application follows a Retrieval-Augmented Generation (RAG) approach.

1. The employee enters a question through the Streamlit interface.
2. Python processes the question.
3. The retrieval component searches the HR policy documents using keyword matching and predefined query expansions.
4. The most relevant policy sections are selected.
5. The selected sections and employee question are sent to the local Llama model through Ollama.
6. The model generates an answer using the retrieved policy information.
7. The application displays the answer and its source documents.

## 4. Knowledge Base

The knowledge base contains five fictional HR policy documents:

- Leave and Time Off
- Working Hours and Attendance
- Remote Work and Flexible Work
- Onboarding and Probation
- Code of Conduct and HR Escalation

The documents are stored in Markdown format in the `policies` folder.

## 5. Retrieval Method

The current prototype uses keyword-based retrieval.

The retrieval component:
- Splits policy documents into sections.
- Extracts section headings.
- Matches question keywords against policy content.
- Applies predefined query expansions for selected HR topics.
- Uses relevance scoring to rank matching sections.
- Returns the highest-scoring sections for the language model.

This is a lightweight retrieval implementation. It does not currently use embeddings, vector databases, or semantic similarity search.

## 6. AI Response Generation

The application uses the Llama 3.2 3B model locally through Ollama.

The model receives:
- The employee's question.
- The policy sections retrieved by Python.
- Instructions to answer using only the supplied policy information.

The application is designed to avoid inventing policy details and to identify when information is not covered.

## 7. Privacy and Cost Considerations

- The language model runs locally through Ollama.
- No paid OpenAI API is required.
- Policy questions are processed on the local machine.
- The prototype uses fictional company policies and contains no real employee records.

## 8. Limitations

- Retrieval is keyword-based rather than semantic.
- The quality of answers depends on the relevance of retrieved policy sections.
- The local model may occasionally produce inaccurate or incomplete responses.
- The application is a portfolio prototype, not a production HR system.
- It does not connect to HRIS, payroll, employee databases, or live company systems.

## 9. Potential Future Improvements

- Implement embedding-based semantic retrieval.
- Introduce a vector database.
- Add document upload and policy update functionality.
- Add automated retrieval evaluation and response-quality testing.
- Introduce role-based access controls.
- Integrate with an HRIS platform in a controlled production environment.

## 10. Disclaimer

Northstar Digital and its policies are fictional and created exclusively for portfolio demonstration purposes. The application does not provide legal or employment advice.
