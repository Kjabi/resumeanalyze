# AI Resume Analyzer & Critique

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-LLM-412991?style=for-the-badge&logo=openai&logoColor=white)

An AI-powered resume critique web application built with **Streamlit**, **PyPDF2**, and **OpenAI**. Upload a PDF resume and receive structured, actionable feedback tailored to your target role.

## Features
- PDF text extraction via `PyPDF2`
- Automated AI resume review and improvement suggestions
- Environment-based API key configuration via `.env`

## Quick Start
```bash
uv sync   # or: pip install streamlit PyPDF2 openai python-dotenv
cp .env.example .env   # add OPENAI_API_KEY
streamlit run main.py
```
