import streamlit as st
import os
import PyPDF2
from dotenv import load_dotenv
import io
from openai import OpenAI

st.set_page_config(page_title="AI Resume Critiqure",page_icon="📑",layout="centered")
st.title("AI Resume Critiqure")
st.markdown("Upload your resume and get AI-powered feedback tailored to your needs!")

