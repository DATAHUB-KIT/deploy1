
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# Streamlit page
st.set_page_config(
    page_title="PDF Summarizer",
    page_icon="📄"
)

st.title("PDF Summarizer using Gemini")
st.write("Upload a PDF and generate an AI summary.")

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("PDF uploaded successfully!")

    # Read PDF
    reader = PdfReader(uploaded_file)

    pdf_text = ""

    for page in reader.pages:
        pdf_text += page.extract_text() or ""

    st.write("Total pages:", len(reader.pages))

    # Summarize button
    if st.button("Summarize PDF"):

        if not pdf_text.strip():
            st.error("No readable text found in this PDF.")
        else:

            with st.spinner("Gemini is summarizing..."):

                try:
                    prompt = f"""
                    Summarize the following PDF content.

                    Provide:
                    1. Main topic
                    2. Important points
                    3. Key findings
                    4. Conclusion

                    Use only the information in the PDF.

                    PDF CONTENT:
                    {pdf_text[:100000]}
                    """

                    response = client.models.generate_content(
                        model="gemini-3.1-flash-lite",
                        contents=prompt
                    )

                    st.subheader(" PDF Summary")
                    st.write(response.text)

                except Exception as e:
                    st.error(f"Error: {e}")
