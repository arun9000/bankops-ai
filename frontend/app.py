
import streamlit as st
import httpx

API_URL = "https://bankops-ai.onrender.com"
# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="BankOps AI | Banking Intelligence",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "active_page" not in st.session_state:
    st.session_state.active_page = "assistant"


# ==================================================
# PREMIUM DARK THEME
# ==================================================

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp {
    background-color: #0B1422;
    color: #EAF2FA;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #081321 !important;
    border-right: 1px solid #263B52 !important;
}

section[data-testid="stSidebar"] > div {
    background: #081321 !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] li {
    color: #DCE9F7 !important;
}

[data-testid="stSidebarCollapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    z-index: 999999 !important;
}

/* HEADINGS */

h1, h2, h3 {
    color: #F1F6FC !important;
}

/* HERO SECTION */

.hero-card {
    background: linear-gradient(120deg, #142B45, #102039);
    padding: 30px;
    border-radius: 16px;
    border: 1px solid #294563;
    margin-bottom: 25px;
}

.hero-title {
    font-size: 32px;
    font-weight: 700;
    color: #FFFFFF;
}

.hero-subtitle {
    color: #A9C0D8;
    font-size: 15px;
    margin-top: 8px;
}

/* METRIC CARDS */

.metric-card {
    background: #122238;
    border: 1px solid #263F5B;
    border-radius: 14px;
    padding: 20px;
    min-height: 110px;
}

.metric-label {
    color: #9CB3CA;
    font-size: 13px;
}

.metric-value {
    color: #FFFFFF;
    font-size: 25px;
    font-weight: 700;
    margin-top: 8px;
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea {
    background: #14263B !important;
    color: #FFFFFF !important;
    border: 1px solid #35516F !important;
}

/* CHAT MESSAGE CONTAINERS */

[data-testid="stChatMessage"] {
    background: #122238 !important;
    border: 1px solid #263F5B !important;
    border-radius: 12px !important;
}

/* CHAT MESSAGE TEXT VISIBILITY */

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] * {
    color: #F8FAFC !important;
}

/* CHAT INPUT */

[data-testid="stChatInput"] textarea {
    background-color: #14263B !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #35516F !important;
    caret-color: #FFFFFF !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #A9C0D8 !important;
    -webkit-text-fill-color: #A9C0D8 !important;
    opacity: 1 !important;
}

/* BUTTONS */

.stButton button {
    background: #1769AA;
    color: white !important;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton button:hover {
    background: #2184CF;
    color: white !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #14263B !important;
    border: 1px solid #35516F !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #FFFFFF !important;
}

/* DIVIDERS */

hr {
    border-color: #263B52;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #7890A8;
    font-size: 12px;
    padding: 25px 0;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SHARED HERO SECTION
# ==================================================

st.markdown("""
<div class="hero-card">
    <div class="hero-title">
        Banking Intelligence, Simplified.
    </div>
    <div class="hero-subtitle">
        Your AI-powered assistant for banking policies,
        operational knowledge and document intelligence.
    </div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("# 🏦 BankOps AI")
    st.caption("INTELLIGENT BANKING OPERATIONS")

    st.divider()
    st.markdown("### Workspace")

    if st.button("💬 Policy Assistant", use_container_width=True):
        st.session_state.active_page = "assistant"
        st.rerun()

    if st.button("📄 Document Library", use_container_width=True):
        st.session_state.active_page = "documents"
        st.rerun()

    if st.button("📊 Insights", use_container_width=True):
        st.session_state.active_page = "insights"
        st.rerun()

    st.divider()
    st.markdown("### Upload Banking Policy")

    uploaded_file = st.file_uploader(
        "Choose a PDF document",
        type=["pdf"],
        key="policy_uploader"
    )

    if uploaded_file is not None:

        if st.button("Upload and Process PDF", use_container_width=True):

            try:
                with st.spinner(
                    "Processing PDF. Large documents may take several minutes..."
                ):

                    response = httpx.post(
                        f"{API_URL}/upload",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                "application/pdf"
                            )
                        },
                        timeout=600.0
                    )

                if response.status_code == 200:

                    result = response.json()

                    if result.get("duplicate"):
                        st.info(
                            "This document already exists in your library."
                        )
                        st.write(
                            f"Existing Document ID: "
                            f"{result.get('existing_document_id')}"
                        )
                    else:
                        st.success("Document processed successfully!")
                        st.write(
                            f"Document ID: {result['document_id']}"
                        )
                        st.write(
                            f"Pages processed: {result['pages_processed']}"
                        )
                        st.write(
                            f"Chunks created: {result['chunks_created']}"
                        )

                else:
                    st.error(f"Upload failed: {response.text}")

            except httpx.TimeoutException:
                st.error(
                    "Upload request timed out. Check the FastAPI terminal "
                    "before retrying to avoid duplicate processing."
                )

            except httpx.RequestError as error:
                st.error(f"Backend connection failed: {error}")

    st.divider()
    st.markdown("### System Status")

    try:
        health = httpx.get(
            f"{API_URL}/health/live",
            timeout=5.0
        )

        if health.status_code == 200:
            st.success("● AI Backend Connected")
        else:
            st.error("● Backend Error")

    except httpx.RequestError:
        st.error("● AI Backend Offline")

    st.caption(
        "Powered by Gemini • FastAPI • PostgreSQL • pgvector"
    )

    st.divider()

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ==================================================
# PAGE 1 - POLICY ASSISTANT
# ==================================================

if st.session_state.active_page == "assistant":

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">AI ENGINE</div>
            <div class="metric-value">Gemini AI</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">KNOWLEDGE STORE</div>
            <div class="metric-value">pgvector</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">DOCUMENT PROCESSING</div>
            <div class="metric-value">RAG Pipeline</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("## 💬 Banking Policy Assistant")

    st.caption(
        "Ask questions about the banking policies and documents "
        "you have uploaded."
    )

    # DISPLAY PREVIOUS MESSAGES

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant" and message.get("sources"):

                with st.expander("📚 View source references"):

                    for index, source in enumerate(
                        message["sources"], start=1
                    ):
                        st.markdown(
                            f"**Source {index}** — "
                            f"Document ID: {source['document_id']} | "
                            f"Page: {source['page']}"
                        )

    question = st.chat_input("Ask a banking policy question...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Analyzing banking documents..."):

                try:
                    response = httpx.post(
                        f"{API_URL}/ask",
                        json={"question": question},
                        timeout=120.0
                    )

                    if response.status_code == 200:

                        result = response.json()

                        answer = result.get(
                            "answer",
                            "No answer was returned."
                        )

                        sources = result.get("sources", [])

                        st.markdown(answer)

                        if sources:

                            with st.expander("📚 View source references"):

                                for index, source in enumerate(
                                    sources, start=1
                                ):
                                    st.markdown(
                                        f"**Source {index}** — "
                                        f"Document ID: {source['document_id']} | "
                                        f"Page: {source['page']}"
                                    )

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer,
                            "sources": sources
                        })

                    else:

                        error_message = (
                            f"Backend error: {response.text}"
                        )

                        st.error(error_message)

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": error_message
                        })

                except httpx.TimeoutException:

                    error_message = (
                        "The question request timed out. "
                        "Please check the backend."
                    )

                    st.error(error_message)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_message
                    })

                except httpx.RequestError as error:

                    error_message = (
                        f"Could not connect to BankOps AI backend: {error}"
                    )

                    st.error(error_message)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_message
                    })


# ==================================================
# PAGE 2 - DOCUMENT LIBRARY
# ==================================================

elif st.session_state.active_page == "documents":

    st.markdown("## 📄 Document Library")

    st.caption(
        "Manage and view your uploaded banking policy documents."
    )

    try:
        response = httpx.get(
            f"{API_URL}/documents",
            timeout=10.0
        )

        if response.status_code == 200:

            data = response.json()
            documents = data.get("documents", [])

            st.metric(
                "Total Uploaded Documents",
                data.get("total_documents", 0)
            )

            st.divider()

            if documents:

                for document in documents:

                    with st.container(border=True):

                        st.markdown(
                            f"### 📄 {document['filename']}"
                        )

                        col1, col2 = st.columns(2)

                        with col1:
                            st.caption(
                                f"Document ID: {document['document_id']}"
                            )

                        with col2:
                            st.caption(
                                f"Uploaded: {document['uploaded_at']}"
                            )

            else:
                st.info(
                    "No documents uploaded yet. "
                    "Upload a PDF using the sidebar."
                )

        else:
            st.error(
                f"Unable to load documents: {response.text}"
            )

    except httpx.RequestError as error:
        st.error(f"Could not connect to backend: {error}")


# ==================================================
# PAGE 3 - INSIGHTS DASHBOARD
# ==================================================

elif st.session_state.active_page == "insights":

    st.markdown("## 📊 Banking Insights")

    st.caption(
        "Live analytics from your document ingestion and vector database."
    )

    try:
        response = httpx.get(
            f"{API_URL}/insights",
            timeout=10.0
        )

        if response.status_code == 200:

            stats = response.json()

            total_documents = stats.get("total_documents", 0)
            total_chunks = stats.get("total_chunks", 0)
            embedded_chunks = stats.get("embedded_chunks", 0)
            embedding_dimensions = stats.get(
                "embedding_dimensions", 0
            )

            coverage = (
                (embedded_chunks / total_chunks) * 100
                if total_chunks > 0 else 0
            )

            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">TOTAL DOCUMENTS</div>
                    <div class="metric-value">{total_documents}</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">TOTAL TEXT CHUNKS</div>
                    <div class="metric-value">{total_chunks}</div>
                </div>
                """, unsafe_allow_html=True)

            st.write("")

            col3, col4 = st.columns(2)

            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">EMBEDDED CHUNKS</div>
                    <div class="metric-value">{embedded_chunks}</div>
                </div>
                """, unsafe_allow_html=True)

            with col4:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">EMBEDDING DIMENSIONS</div>
                    <div class="metric-value">{embedding_dimensions}</div>
                </div>
                """, unsafe_allow_html=True)

            st.write("")
            st.markdown("### 🧠 Vector Processing Coverage")

            st.progress(coverage / 100)

            st.markdown(
                f"**{coverage:.1f}%** of document chunks have embeddings."
            )

            st.divider()
            st.markdown("### Database Overview")

            st.write(f"📄 Documents indexed: **{total_documents}**")
            st.write(f"🧩 Text chunks stored: **{total_chunks}**")
            st.write(f"🔢 Embedded chunks: **{embedded_chunks}**")
            st.write(
                f"📐 Vector dimensions: **{embedding_dimensions}**"
            )

            if total_chunks == embedded_chunks and total_chunks > 0:
                st.success("All stored chunks have embeddings.")

            elif total_chunks == 0:
                st.info(
                    "Upload a PDF to begin building your knowledge base."
                )

            else:
                st.warning(
                    "Some chunks do not have embeddings yet."
                )

            if st.button("🔄 Refresh Insights"):
                st.rerun()

        else:
            st.error(
                f"Unable to load insights: {response.text}"
            )

    except httpx.RequestError as error:
        st.error(f"Could not connect to backend: {error}")


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="footer">
    BankOps AI | Intelligent Banking Operations Agent<br>
    Built with Streamlit, FastAPI, Gemini AI and PostgreSQL + pgvector
</div>
""", unsafe_allow_html=True)
