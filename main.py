import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
import gradio as gr
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_community.chat_message_histories import FileChatMessageHistory

# Load environment variables
load_dotenv()

SESSION_ID = "claude_chat_user1"
HISTORY_DIR = "./history"
os.makedirs(HISTORY_DIR, exist_ok=True)


# Initialize Claude chatbot
def make_chatbot(model="claude-3-haiku-20240307", temperature=0.5, max_tokens=1024):
    return ChatAnthropic(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY")
    )


# Initialize Claude Opus evaluator
def make_evaluator(model="claude-3-opus-20240229"):
    return ChatAnthropic(
        model=model,
        temperature=0.0,
        max_tokens=1024,
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY")
    )


# Evaluation logic
def evaluate_answer(evaluator, question, answer):
    eval_prompt = (
        "You are an AI evaluator. Be strict.\n"
        "Rate the assistant's response for correctness, helpfulness, and clarity.\n\n"
        f"User asked:\n{question}\n\n"
        f"Assistant responded:\n{answer}\n\n"
        "Reply ONLY with a JSON object like:\n"
        '{"correct": true/false, "feedback": "short feedback about correctness or mistake"}'
    )
    try:
        response = evaluator.invoke([HumanMessage(content=eval_prompt)])
        return json.loads(response.content)
    except json.JSONDecodeError:
        return {"correct": False, "feedback": "❌ Could not parse evaluation JSON."}
    except Exception as e:
        return {"correct": False, "feedback": f"❌ Evaluation error: {str(e)}"}


# Chat history and bots
chatbot = make_chatbot()
evaluator = make_evaluator()
history_path = Path(HISTORY_DIR) / f"{SESSION_ID}.json"
history = FileChatMessageHistory(str(history_path))

if not history.messages:
    history.add_message(SystemMessage(content=(
        "You are Claude, a helpful and friendly AI tutor.\n"
        "Your goal is to answer clearly, concisely, and helpfully."
    )))


# Chat handler
def chat(user_input, chat_history):
    history.add_message(HumanMessage(content=user_input))
    yield chat_history + [{"role": "user", "content": user_input}], chat_history, ""

    try:
        response = chatbot.invoke(history.messages)
        full_reply = response.content
    except Exception as e:
        full_reply = f"⚠️ Claude failed to respond: {str(e)}"

    history.add_message(response)

    # Evaluate answer
    eval_result = evaluate_answer(evaluator, user_input, full_reply)

    # Simulated streaming
    streamed_reply = ""
    for word in full_reply.split():
        streamed_reply += word + " "
        yield (
            chat_history + [
                {"role": "user", "content": user_input},
                {"role": "assistant", "content": streamed_reply.strip()}
            ],
            chat_history,
            ""
        )
        time.sleep(0.03)

    # Final message formatting
    chat_history.append({"role": "user", "content": f"👤 **You**:\n{user_input}"})
    chat_history.append({
        "role": "assistant",
        "content": (
            f"🤖 **AI**:\n{full_reply.strip()}"
            f"\n\n---\n"
            f"**✅ Correct**: {eval_result.get('correct', False)}\n"
            f"**💬 Feedback**: {eval_result.get('feedback', '⚠️ No feedback.')}"
        )
    })

    yield chat_history, chat_history, ""


# UI Layout (Responsive)
with gr.Blocks(css="body { overflow: hidden; }") as ui:
    gr.Markdown("## 🤖 AI Chatbot with Auto-Evaluation")

    state = gr.State([])

    with gr.Row():
        chatbot_output = gr.Chatbot(
            label="Claude Tutor",
            type="messages",
            height=400,  # Reduced height
            show_label=True,
            show_copy_button=True
        )

    with gr.Row():
        msg = gr.Textbox(
            placeholder="Ask me anything...",
            label="Your question",
            lines=1,
            interactive=True,
            autofocus=True
        )

    msg.submit(chat, inputs=[msg, state], outputs=[chatbot_output, state, msg])

# Run app
if __name__ == "__main__":
    ui.launch()
