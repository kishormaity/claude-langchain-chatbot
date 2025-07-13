# 🤖 Claude AI Chatbot with Auto Evaluation

A conversational AI chatbot built using **Claude 3 Haiku**, with automatic response evaluation powered by **Claude 3 Opus**. This project simulates human-like interactions and provides real-time response feedback. Developed using **LangChain** and **Gradio**, it offers an intuitive and responsive interface for research, experimentation, and intelligent dialogue.

---

## ✨ Features

- 🧠 **Conversational Agent with Claude 3 Haiku**  
  Engage in context-aware conversations with high-quality, fluent responses.

- ✅ **Auto-Evaluation with Claude 3 Opus**  
  Each chatbot response is evaluated in real-time using Claude Opus for coherence and accuracy.

- 💬 **Human-Like Typing Simulation**  
  Streamed output gives the feel of a natural typing pace for better UX.

- 💾 **Persistent Conversation History**  
  Chat logs are saved across sessions to maintain context.

- 🌐 **Interactive Web UI with Gradio**  
  Modern, responsive interface for seamless interaction.

---

## 🛠️ Installation Guide

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create Environment Variables

Create a `.env` file in the root directory and add your [Anthropic API key](https://docs.anthropic.com/claude/docs/api-keys):

```env
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

### 3. Set Up Python Environment

We recommend creating a virtual environment:

```bash
# Create virtual environment
python -m venv .venv

# Activate the virtual environment
# On macOS/Linux:
source .venv/bin/activate

# On Windows:
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Chatbot

Launch the chatbot locally using:

```bash
python main.py
```

Once the server is running, open your browser and navigate to:

```
http://127.0.0.1:7860
```

---

## 📂 Project Structure

```
├── main.py              # Entry point for the application
├── components/          # Chat logic, UI, evaluation modules
├── utils/               # Helper functions and configuration
├── .env                 # API keys and environment variables
├── requirements.txt     # Python dependency list
└── README.md            # Project documentation
```

---

## 📌 Requirements

- Python 3.9 or higher
- Gradio
- LangChain
- anthropic
- python-dotenv

Install dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🧪 Example Workflow

1. Start the app using `python main.py`.
2. Type a message in the chat window.
3. Claude 3 Haiku generates a response.
4. Claude 3 Opus evaluates and scores the response (e.g., relevance, clarity).
5. Chat history is saved and stream-rendered for a natural UX.

---

## 📃 License

This project is licensed under the [MIT License](LICENSE).  
Feel free to use, modify, and distribute it under the terms of the license.

---

## 🙋‍♀️ Contributing

We welcome contributions! If you'd like to fix a bug, improve features, or add enhancements:

1. Fork the repository.
2. Create a new branch.
3. Commit your changes.
4. Submit a pull request.

Please open an issue first for major changes to discuss what you would like to propose.

---

## 📬 Contact

For feedback, questions, or collaborations, feel free to reach out via GitHub issues or email.

---
