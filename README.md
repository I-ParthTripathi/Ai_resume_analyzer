# 🚀 DeepSeek Janus‑Pro‑7B • Streamlit Integration

**Beautiful, production-ready GitHub repo** that contains:
- A Streamlit demo app (text + multimodal)  
- 3 inference modes: **DeepSeek API**, **Local Transformers**, **VLLM**  
- Full **project report** (PDF & DOCX), code, illustrations, and CI workflow

---

## 🔎 What’s inside
```
deepseek-streamlit-repo/
├── README.md
├── LICENSE
├── requirements.txt
├── app.py
├── utils/
│   ├── api_client.py
│   ├── local_inference.py
│   └── vllm_client.py
├── assets/
│   ├── logo.svg
│   ├── hero.png
│   └── architecture.svg
├── docs/
│   ├── DeepSeek_Streamlit_Project_Report.pdf
│   └── DeepSeek_Streamlit_Project_Report.docx
├── .github/
│   └── workflows/
│       └── ci.yml
└── CONTRIBUTING.md
```

---

## 🧭 Quick start (local)
```bash
git clone https://github.com/<your-username>/deepseek-streamlit-repo.git
cd deepseek-streamlit-repo
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate.bat    # Windows
pip install -r requirements.txt
export DEEPSEEK_API_KEY="sk-..."
streamlit run app.py
```

> Tip: For **local inference** you need a capable GPU (16GB+ VRAM). Otherwise use the **DeepSeek API** mode.

---

## 🖼️ Screenshots & illustrations
Placeholders exist in `assets/`. Replace them with your own images for branding.

## 📄 Report
Full academic project report included in `docs/` (PDF and DOCX) — ready to attach to your submission.

## 🧾 License
MIT — feel free to use & adapt.

---

### ❤️ Made with :coffee: and Python — enjoy!


---

## 🎬 Demo GIF

![Demo GIF](assets/demo.gif)

---

## 🐳 Docker (Run locally)

Build and run the Docker image locally:

```bash
docker build -t deepseek-streamlit-app:latest .
docker run -e DEEPSEEK_API_KEY="sk-..." -p 8501:8501 deepseek-streamlit-app:latest
```

---

## ⚙️ GitHub Actions — Publish Docker image to GHCR

A workflow is included at `.github/workflows/publish-image.yml`.  
It builds and pushes the Docker image to GitHub Container Registry (`ghcr.io`). The action uses the repository's `GITHUB_TOKEN` so **no extra secret is required** for basic push to ghcr under the same user/org.

If you prefer Docker Hub, replace the login/push steps with Docker Hub actions and set `DOCKER_USERNAME` and `DOCKER_PASSWORD` secrets.

---

## 🖼️ Screenshots

Screenshots are in `assets/`:
- `assets/screen1.png` — Text chat UI
- `assets/screen2.png` — Image captioning UI
- `assets/screen3.png` — Image generation UI

Replace these with real screenshots from your run for a nicer repo.

