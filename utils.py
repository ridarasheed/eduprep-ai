import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    api_key = st.secrets["GEMINI_API_KEY"]

client = genai.Client(api_key=api_key)


def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        return response.text

    except errors.ServerError:
        return "⚠️ Gemini servers are currently busy. Please try again in a few moments."

    except Exception as e:
        return "⚠️ Something went wrong while contacting Gemini. Please try again."