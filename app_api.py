import os
import gradio as gr
from huggingface_hub import InferenceClient

HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    raise RuntimeError("لطفاً متغیر محیطی HF_TOKEN را تنظیم کنید.")

# MODEL_NAME = "meta-llama/Meta-Llama-3-8B-Instruct"
# MODEL_NAME = "google/gemma-2-9b-it"
# MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
# MODEL_NAME = "microsoft/Phi-3-mini-4k-instruct"
# MODEL_NAME = "mistralai/Mistral-7B-Instruct-v0.3"
MODEL_NAME = "meta-llama/Meta-Llama-3-8B-Instruct"

client = InferenceClient(
    model=MODEL_NAME,
    token=HF_TOKEN,           
)

SYSTEM_PROMPT = (
    "تو یک دستیار چت فارسی هستی. "
    "کوتاه، واضح و خودمونی جواب بده. اگر کاربر انگلیسی نوشت، انگلیسی جواب بده."
)

def build_messages(user_message, history):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for u, b in history:
        messages.append({"role": "user", "content": u})
        messages.append({"role": "assistant", "content": b})
    messages.append({"role": "user", "content": user_message})
    return messages

def chat(user_message, history):
    messages = build_messages(user_message, history)

    completion = client.chat_completion(
        messages=messages,
        max_tokens=200,
        temperature=0.6,
        top_p=0.9,
    )

    reply = completion.choices[0].message.content.strip()
    history.append((user_message, reply))
    return history, ""

with gr.Blocks(title="Hugging Face Chatbot") as demo:
    gr.Markdown("## 🤖 چت‌بات  ")
    chatbot = gr.Chatbot(height=420)  
    state = gr.State([])
    msg = gr.Textbox(label="پیام شما", placeholder="سلام! یه سوال دارم...")
    clear = gr.Button("پاک کردن گفتگو")

    msg.submit(chat, [msg, state], [chatbot, msg])
    clear.click(lambda: ([], ""), None, [chatbot, msg])

if __name__ == "__main__":
    demo.launch()
