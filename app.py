import streamlit as st
from pypdf import PdfReader
from openai import OpenAI
from dotenv import load_dotenv
import os

# CARREGAR .env
load_dotenv()

# PEGAR CHAVE API
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

st.set_page_config(
    page_title="GeoMind AI",
    page_icon="assets/logo.png",
    layout="wide"
)
def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

with st.sidebar:

    st.image("assets/logo.png", use_container_width=True)

    st.write("""
    AI assistant in development to help professionals analyze technical documents faster and more efficiently.
    """)

    st.divider()

    st.subheader("Technologies")

    st.markdown("""
    - Python
    - OpenAI API
    - Streamlit
    - PDF Processing
    - Artificial Intelligence
    """)

st.title("GeoMind AI")
st.write("Intelligent assistant for technical GIS documents.")
st.sidebar.markdown(
    '<div class="signature">by Kauê Fontes</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Upload a PDF document",
    type=["pdf"]
)

if uploaded_file:

    st.success("PDF uploaded successfully!")

    pdf = PdfReader(uploaded_file)

    text = ""

    for page in pdf.pages:
        text += page.extract_text()

    st.subheader("Ask questions about the document")

    user_question = st.text_input(
        "Type your question"
    )

    if user_question:

        with st.spinner("Analyzing document..."):

            try:

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "system",
                            "content": f"""
                            You are an assistant specialized in technical GIS documents.

                            Document content:
                            {text}
                            """
                        },
                        {
                            "role": "user",
                            "content": user_question
                        }
                    ]
                )

                answer = response.choices[0].message.content

                st.subheader("🤖 AI Response")
                st.write(answer)

            except Exception as e:
                st.error(f"Error: {e}")