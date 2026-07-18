import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Resume Q&A",
    page_icon="📄",
    layout="centered"
)

# ── Custom CSS ──────────────────────────────────────────
st.markdown("""
    <style>
    html, body, [class*="css"] {
        font-family: 'Segoe UI', sans-serif;
    }
    .stApp {
        background-color: #f0f4f8;
    }
    .title-block {
        background-color: #0a2342;
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    .title-block h1 {
        color: #ffffff;
        font-size: 2rem;
        margin: 0;
    }
    .title-block p {
        color: #a8c4e0;
        margin: 0.5rem 0 0 0;
        font-size: 0.95rem;
    }
    .section-card {
        background-color: #ffffff;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        border-left: 5px solid #1a6496;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    .section-card h3 {
        color: #0a2342;
        margin-top: 0;
    }
    .stButton > button {
        background-color: #1a6496;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        width: 100%;
    }
    .stButton > button:hover {
        background-color: #0a2342;
    }
    .success-msg {
        background-color: #d4edda;
        color: #155724;
        padding: 0.75rem 1rem;
        border-radius: 8px;
        border-left: 4px solid #28a745;
        margin-top: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# ── Session state init ──────────────────────────────────
if "page" not in st.session_state:
    st.session_state["page"] = "upload"
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []
if "resume_name" not in st.session_state:
    st.session_state["resume_name"] = ""


# ══════════════════════════════════════════════════════
# PAGE 1: Upload
# ══════════════════════════════════════════════════════
if st.session_state["page"] == "upload":

    st.markdown("""
        <div class="title-block">
            <h1>📄 Resume Q&A Assistant</h1>
            <p>Upload a candidate resume to get started</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div class="section-card">
            <h3>📁 Upload Resume</h3>
        </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Choose a PDF resume", type=["pdf"])

    if uploaded_file:
        if st.button("Upload & Continue →"):
            with st.spinner("Indexing resume..."):
                response = requests.post(
                    f"{API_URL}/upload",
                    files={"file": (uploaded_file.name, uploaded_file, "application/pdf")}
                )
            if response.status_code == 200:
                st.session_state["resume_name"] = uploaded_file.name
                st.session_state["page"] = "chat"
                st.rerun()
            else:
                st.error(f"Upload failed: {response.text}")

    st.markdown("""
        <hr style="margin-top: 3rem; border-color: #c8d8e8;">
        <p style="text-align:center; color:#6c8ea4; font-size:0.85rem;">
            Built with LangGraph · ChromaDB · Groq · Streamlit
        </p>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════
# PAGE 2: Chat
# ══════════════════════════════════════════════════════
elif st.session_state["page"] == "chat":

    st.markdown(f"""
        <div class="title-block">
            <h1>💬 Resume Q&A Assistant</h1>
            <p>Chatting about: {st.session_state['resume_name']}</p>
        </div>
    """, unsafe_allow_html=True)

    if st.button("← Upload Another Resume"):
        st.session_state["page"] = "upload"
        st.session_state["chat_history"] = []
        st.session_state["resume_name"] = ""
        st.rerun()

    # ── Chat history ────────────────────────────────
    for chat in st.session_state["chat_history"]:
        with st.chat_message("user"):
            st.write(chat["question"])
        with st.chat_message("assistant"):
            st.write(chat["answer"])

    # ── Chat input ──────────────────────────────────
    question = st.chat_input("Ask anything about the candidate...")

    if question:
        with st.chat_message("user"):
            st.write(question)
        with st.spinner("Thinking..."):
            response = requests.post(
                f"{API_URL}/ask",
                json={"question": question}
            )
        if response.status_code == 200:
            answer = response.json()["answer"]
            st.session_state["chat_history"].append({
                "question": question,
                "answer":   answer
            })
            with st.chat_message("assistant"):
                st.write(answer)
        else:
            st.error(f"Error: {response.text}")

    st.markdown("""
        <hr style="margin-top: 3rem; border-color: #c8d8e8;">
        <p style="text-align:center; color:#6c8ea4; font-size:0.85rem;">
            Built with LangGraph · ChromaDB · Groq · Streamlit
        </p>
    """, unsafe_allow_html=True)