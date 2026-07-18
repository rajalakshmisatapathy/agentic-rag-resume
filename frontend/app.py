import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Resume Q&A", page_icon="📄")
st.title("📄 Agentic RAG Resume Q&A")
st.caption("Upload a resume and ask questions about the candidate.")

# ── Upload section ──────────────────────────────────────
st.header("1. Upload Resume")
uploaded_file = st.file_uploader("Choose a PDF resume", type=["pdf"])

if uploaded_file and not st.session_state.get("uploaded"):
    with st.spinner("Uploading and indexing..."):
        response = requests.post(
            f"{API_URL}/upload",
            files={"file": (uploaded_file.name, uploaded_file, "application/pdf")}
        )
    if response.status_code == 200:
        st.session_state["uploaded"] = True
        st.success(response.json()["message"])
    else:
        st.error(f"Upload failed: {response.text}")

# ── Question section ────────────────────────────────────
st.header("2. Ask a Question")
question = st.text_input("Enter your question about the candidate:")

if st.button("Ask") and question:
    with st.spinner("Thinking..."):
        response = requests.post(
            f"{API_URL}/ask",
            json={"question": question}
        )
    if response.status_code == 200:
        data = response.json()
        st.markdown(f"**Answer:** {data['answer']}")
    else:
        st.error(f"Error: {response.text}")