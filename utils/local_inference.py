from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

tokenizer = AutoTokenizer.from_pretrained("deepseek-ai/Janus-Pro-7B", use_fast=True)
model = AutoModelForCausalLM.from_pretrained("deepseek-ai/Janus-Pro-7B", torch_dtype=torch.float16, device_map="auto")

def ask_local_model(prompt, max_tokens=300, temperature=0.7):
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(**inputs, max_new_tokens=max_tokens, temperature=temperature)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)
