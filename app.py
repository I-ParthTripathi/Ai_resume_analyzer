import streamlit as st
from utils.api_client import ask_deepseek_api
from utils.local_inference import ask_local_model
from utils.vllm_client import ask_vllm_model
from PIL import Image
import os

st.set_page_config(page_title="DeepSeek Janus-Pro-7B", layout="wide", page_icon="🤖")
st.title("🤖 DeepSeek Janus‑Pro‑7B — Streamlit Integration")
st.markdown("A multimodal demo app with **API**, **Local**, and **VLLM** inference modes.")

# Sidebar controls
with st.sidebar:
    st.header("Settings")
    mode = st.selectbox("Inference Mode", ["DeepSeek API", "Local Transformers", "VLLM Server"])
    max_tokens = st.slider("Max tokens", 64, 1024, 300)
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, step=0.05)

if "history" not in st.session_state:
    st.session_state.history = []

# Main UI
prompt = st.text_area("Enter your prompt", height=180)
col1, col2 = st.columns([3,1])

with col2:
    if st.button("Clear Chat"):
        st.session_state.history = []

if st.button("Generate"):
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Generating..."):
            if mode == "DeepSeek API":
                resp = ask_deepseek_api(prompt, max_tokens=max_tokens, temperature=temperature)
            elif mode == "Local Transformers":
                resp = ask_local_model(prompt, max_tokens=max_tokens, temperature=temperature)
            else:
                resp = ask_vllm_model(prompt, max_tokens=max_tokens, temperature=temperature)
        st.session_state.history.append(("User", prompt))
        st.session_state.history.append(("AI", resp))

for sender, text in st.session_state.history[::-1]:
    if sender == "User":
        st.markdown(f"**🧑 User:** {text}")
    else:
        st.markdown(f"**🤖 DeepSeek:** {text}")

# Optional image upload (multimodal)
st.divider()
st.header("Image → Caption (Vision)")
uploaded = st.file_uploader("Upload an image (jpg/png)", type=["jpg","png"])
if uploaded:
    img = Image.open(uploaded)
    st.image(img, caption="Uploaded image", use_column_width=True)
    if st.button("Describe image"):
        with st.spinner("Analyzing image..."):
            desc = ask_deepseek_api(f"Describe this image: [binary]", max_tokens=200)
            st.write(desc)

