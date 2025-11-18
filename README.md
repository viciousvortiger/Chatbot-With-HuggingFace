# HF Chatbot – AI Course Project

This is a simple chatbot built for an undergraduate Artificial Intelligence course.

- **Backend**: Python + `huggingface_hub` InferenceClient
- **Model**: `meta-llama/Meta-Llama-3-8B-Instruct` (hosted on Hugging Face)
- **UI**: Gradio web interface

The app sends the conversation history to a large language model (LLM) on Hugging Face Inference API and displays the model's replies in a chat-like interface.

## How to run locally

```bash
# 1) Create & activate virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 2) Install dependencies
pip install -r requirements.txt

# 3) Set your Hugging Face token (do NOT hardcode it in code)
# PowerShell (Windows):
$env:HF_TOKEN = "hf_your_token_here"

# 4) Run the app
python app_api.py
```
