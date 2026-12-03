
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

# Load local environment variables
load_dotenv()

# Get API key from local .env or Streamlit Cloud Secrets
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        st.error("Gemini API key not configured.")
        st.info("Add GEMINI_API_KEY to Streamlit Cloud Secrets.")
        st.stop()

# Initialize Gemini
client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="PDF Summarizer",
    page_icon="📄"
)

st.title("📄 PDF Summarizer using Gemini")
st.write("Upload a PDF and generate an AI summary.")

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_file:

    reader = PdfReader(uploaded_file)
    pdf_text = ""

    for page in reader.pages:
        pdf_text += page.extract_text() or ""

    st.success("PDF uploaded successfully!")
    st.write("Total pages:", len(reader.pages))

    if st.button("Summarize PDF"):

        if not pdf_text.strip():
            st.error("No readable text found in PDF.")

        else:
            with st.spinner("Gemini is summarizing..."):

                try:
                    prompt = f"""
                    Summarize this PDF.

                    Include:
                    1. Main topic
                    2. Important points
                    3. Key findings
                    4. Conclusion

                    Use only the provided PDF content.

                    PDF CONTENT:
                    {pdf_text[:100000]}
                    """

                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=prompt
                    )

                    st.subheader("PDF Summary")
                    st.write(response.text)

                except Exception as e:
                    st.error(f"Gemini API error: {e}")
