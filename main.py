import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("AI Report Summarizer")

user_input = st.text_area("Paste your report")

if st.button("Summarize"):

    response = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": f"Summarize this:\n{user_input}"
            }
        ],
        model="llama3-8b-8192"
    )

    st.write(response.choices[0].message.content)