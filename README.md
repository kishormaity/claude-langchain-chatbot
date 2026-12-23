
<h1 align="center">Claude AI Chatbot with Automated Evaluation</h1>

<p align="center">
  Conversational AI | LLM-as-a-Judge | Response Quality Evaluation
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Anthropic-Claude-D97757?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white"/>
  <img src="https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge&logo=gradio&logoColor=white"/>
</p>

---

## Overview

An intelligent conversational AI application developed using Anthropic Claude, LangChain and Gradio.

The project explores a dual-LLM architecture that separates conversational response generation from automated response quality evaluation.

The original implementation uses Claude 3 Haiku to generate conversational responses and Claude 3 Opus to assess those responses, demonstrating the LLM-as-a-Judge approach.

The application is designed for experimentation with conversational AI, prompt engineering, automated LLM evaluation and interactive AI applications.

---

## Key Features

- Context-aware conversational responses
- Dual-model architecture for generation and evaluation
- Automated response quality assessment
- Conversation history management
- Natural typing simulation
- Interactive Gradio chat interface
- Anthropic API integration through LangChain
- Environment-based API credential management

---

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Gradio Chat Interface]
    B --> C[LangChain Conversation Pipeline]

    D[Conversation History] --> C

    C --> E[Response Generation Model]
    E --> F[Generated Response]

    F --> G[LLM Evaluation Model]
    C --> G

    G --> H[Response Quality Feedback]

    F --> I[Chat Output]
    H --> I

    I --> B
    F --> D
```

---

## Core Components

### 1. Conversational Agent

The response generation model processes the user's message and available conversation context to generate relevant conversational responses.

The original implementation uses Claude 3 Haiku for this responsibility.

### 2. LLM-as-a-Judge

A separate evaluator model assesses the quality of the generated response.

The original implementation uses Claude 3 Opus as the evaluator.

Potential evaluation criteria include:

- Relevance
- Clarity
- Coherence
- Accuracy
- Contextual consistency

This architecture demonstrates how language models can be used not only to generate content but also to evaluate generated responses.

Automated evaluation is a quality signal, not independent proof of factual correctness.

### 3. Conversation History

Conversation history provides context for subsequent interactions, supporting continuity across dialogue turns.

### 4. LangChain Integration

LangChain connects the application's conversational and evaluation workflows with the Anthropic language models.

### 5. Gradio Interface

Gradio provides an interactive browser-based interface for entering messages, viewing responses and experimenting with the chatbot.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM Provider | Anthropic |
| Original Generation Model | Claude 3 Haiku |
| Original Evaluation Model | Claude 3 Opus |
| LLM Framework | LangChain |
| User Interface | Gradio |
| Configuration | python-dotenv |
| API Integration | Anthropic Python SDK |
| Version Control | Git, GitHub |

---

## Project Structure

```text
claude-langchain-chatbot/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| `main.py` | Application entry point |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Git exclusion rules |
| `README.md` | Project documentation |

A local `.env` file is required for API configuration.

---

## Model Compatibility

The original project was developed using Claude 3 Haiku and Claude 3 Opus.

These models have since been retired from the Anthropic API. Running the original implementation requires migrating to supported Claude models and checking compatibility with the installed Anthropic and LangChain packages.

The original architecture has been retained for educational and historical reference.

Refer to the official documentation:

- [Claude Model Deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- [Claude Platform Documentation](https://platform.claude.com/docs/)
- [LangChain Documentation](https://docs.langchain.com/)
- [Gradio Documentation](https://www.gradio.app/docs)

---

## Getting Started

### Prerequisites

- Python
- Git
- Anthropic API key
- Access to supported Claude models

### 1. Clone the Repository

```bash
git clone https://github.com/kishormaity/claude-langchain-chatbot.git
cd claude-langchain-chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```dotenv
ANTHROPIC_API_KEY=your_anthropic_api_key
```

Never commit API keys or environment files to GitHub.

### 5. Check Model Compatibility

Before starting the application, update retired model identifiers and resolve any dependency compatibility issues.

### 6. Run the Application

```bash
python main.py
```

The original application uses the following local Gradio address:

```text
http://127.0.0.1:7860
```

Anthropic API requests may incur usage charges.

---

## Application Workflow

1. The user enters a message through the Gradio interface.
2. LangChain processes the message and conversation context.
3. The generation model produces a conversational response.
4. The evaluator model assesses the generated response.
5. The application displays the output and evaluation feedback.
6. Conversation history provides context for subsequent interactions.

---

## Engineering Concepts Demonstrated

- Large Language Model integration
- Dual-model LLM architecture
- LLM-as-a-Judge evaluation
- Prompt engineering
- Conversation context management
- API-based inference
- Automated response assessment
- Interactive AI application development

---

## Limitations

- Automated LLM evaluation may introduce evaluator bias.
- Generated responses may contain inaccurate information.
- Response evaluation introduces additional API latency and cost.
- Long conversations may increase token consumption.
- The original model identifiers are no longer supported.
- Production-scale reliability has not been established.

---

## Future Improvements

- Migration to actively supported Claude models
- Configurable generation and evaluation models
- Structured evaluation outputs
- Standardized evaluation datasets
- Human evaluation and benchmark comparisons
- Token consumption and latency monitoring
- Provider fallback mechanisms
- Retrieval-Augmented Generation (RAG)
- Improved conversation memory management
- Automated regression testing

---

## Developer

**Kishor Maity**

B.Tech Computer Science and Engineering | BIT Mesra '27

AI/ML Engineering | LLM Engineering | Agentic AI | Software Development

- [GitHub](https://github.com/kishormaity)
- [LinkedIn](https://www.linkedin.com/in/kishor-maity/)
- [Portfolio](https://kishor-maity-portfolio.netlify.app/)

---

<p align="center">
  Developed to explore conversational AI and automated LLM evaluation.
</p>
