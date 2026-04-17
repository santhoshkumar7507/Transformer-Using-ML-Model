# 🤖 AI Text Summarizer: Transformer-Powered Intelligence

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Framework-black?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![HuggingFace](https://img.shields.io/badge/%F0%9F%A4%97-Transformers-yellow?style=for-the-badge)](https://huggingface.co/transformers/)
[![Architecture](https://img.shields.io/badge/Model-BART-red?style=for-the-badge)](https://huggingface.co/facebook/bart-large-cnn)

> **Transforming long-form content into punchy, meaningful insights using state-of-the-art Natural Language Processing.**

---

## ✨ Features

- **🚀 State-of-the-Art Summarization**: Leverages Facebook's **BART (Bidirectional and Auto-Regressive Transformers)** model for near-human level abstraction.
- **🎨 Premium Web UI**: A modern, glassmorphic interface built with Flask and Vanilla CSS for a seamless user experience.
- **⚡ Dual-Mode Execution**:
  - **Neural Mode**: High-accuracy summarization using Transformer weights.
  - **Extraction Mode**: Fast, lightweight summary generation using advanced TF-IDF logic (Offline-friendly).
- **📱 Responsive Design**: Optimized for everything from widescreen monitors to mobile devices.
- **📊 Real-time Stats**: Track compression ratios, word counts, and processing time instantly.

---

## 🛠️ Tech Stack

- **Backend**: Python 3.11, Flask
- **ML Engine**: HuggingFace Transformers, PyTorch
- **Model**: `sshleifer/distilbart-cnn-6-6` (Optimized for speed/accuracy balance)
- **Frontend**: HTML5, CSS3 (Custom Glassmorphism), Modern JavaScript

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/santhoshkumar7507/Transformer-Using-ML-Model.git
cd Transformer-Using-ML-Model
```

### 2. Setup Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r text-summarizer/requirements.txt
```

### 4. Run the App
```bash
cd text-summarizer
python app.py
```
Open **http://127.0.0.1:5000** in your browser to start summarizing!

---

## ⚙️ Configuration

Tweak the behavior in `text-summarizer/config.py`:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `MAX_INPUT_LENGTH` | 1024 | Max words/tokens to process |
| `MAX_SUMMARY_LENGTH` | 150 | Target length of summary |
| `FORCE_OFFLINE` | `True` | Set to `False` to download & use AI Model |
| `USE_GPU` | `False` | Enable CUDA acceleration if available |

---

## 📸 Screenshots

| 🖥️ Modern Dashboard | ⚡ Processing Power |
|:---:|:---:|
| Highly intuitive input area | Real-time statistics & visual feedback |

---

## 🛡️ License

Distributed under the MIT License. See `LICENSE` for more information.

---

<p align="center">
  Developed with ❤️ by <a href="https://github.com/santhoshkumar7507">Santhosh Kumar</a>
</p>
