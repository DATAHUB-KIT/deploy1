import streamlit as st
from google import genai

# --------------------------------
# 1. Streamlit Page Configuration
# --------------------------------
st.set_page_config(
    page_title="Gemini Hello World",
    page_icon="🤖",
    layout="centered"
)

# --------------------------------
# 2. Get API Key from Streamlit Secrets
# --------------------------------
try:
    api_key = st.secrets["GEMINI_API_KEY"]

    # Initialize Gemini client
    client = genai.Client(api_key=api_key)

except Exception:
    st.error(
        "Gemini API key not found. "
        "Please configure GEMINI_API_KEY in Streamlit Secrets."
    )
    st.stop()

# --------------------------------
# 3. Application UI
# --------------------------------
st.title("🤖 Hello World - Gemini AI")

st.write("Welcome to your Gemini AI application!")

st.divider()

# --------------------------------
# 4. User Input
# --------------------------------
question = st.text_input(
    "Enter your question:",
    placeholder="Ask anything..."
)

# --------------------------------
# 5. Generate Gemini Response
# --------------------------------
if st.button("Ask Gemini", type="primary"):

    if question.strip():

        with st.spinner("Gemini is thinking..."):

            try:
                response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=question
                )

                st.success("Gemini Response")

                st.write(response.text)

            except Exception as e:
                st.error(f"Error generating response: {e}")

    else:
        st.warning("Please enter a question.")