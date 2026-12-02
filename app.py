
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(page_title="AI Interview Assistant")

st.title("AI_INTERVIEW_ASSISTANT")
st.caption("Developed by Maniram")

# Select job role
role = st.selectbox(
    "Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Full Stack Developer"
    ]
)

# Enter interview question
question = st.text_area(
    "Enter your interview question",
    "Explain Machine Learning concepts?"
)

# Generate response
if st.button("Generate Response"):

    try:
        # Get API key from Streamlit secrets
        api_key = st.secrets["grok_api_key"]

        # Initialize Groq client
        client = Groq(api_key=api_key)

        # Generate AI response
        response = client.chat.completions.create(
            model="qwen/qwen3-32b",
            messages=[
                {
                    "role": "system",
                    "content": f"""
                    You are an expert AI interview assistant.
                    The selected job role is {role}.
                    Provide clear, accurate, and interview-focused answers.
                    Explain concepts with examples.
                    """
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.7,
            max_tokens=1000
        )

        # Display output
        output = response.choices[0].message.content

        st.subheader("AI Generated Interview Answer")
        st.write(output)

    except Exception as e:
        st.error(f"Error: {e}")





  
  
