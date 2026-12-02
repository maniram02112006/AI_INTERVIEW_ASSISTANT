import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI_INTERVIEW_ASSISTANT")
st.title("AI_INTERVIEW_ASSISTANT")
st.caption("Developed by maniram")

role=st.selectbox("job role"{"python developer","java developer","Data Analyst","Full stock developer"])
if st.button("Generate response"):  

  role =st.secrets("grok_api_key")
  client = Groq(api_key =key)

if st.button("Generate response"):
  
