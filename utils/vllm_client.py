from openai import OpenAI
import os

# Requires vllm openai-compatible server running locally (see docs)
client = OpenAI(base_url=os.getenv("VLLM_BASE_URL", "http://127.0.0.1:8000/v1"), api_key="EMPTY")

def ask_vllm_model(prompt, max_tokens=300, temperature=0.7):
    resp = client.chat.completions.create(
        model="deepseek-ai/Janus-Pro-7B",
        messages=[{"role":"user","content":prompt}],
        max_tokens=max_tokens,
        temperature=temperature
    )
    return resp.choices[0].message.content
