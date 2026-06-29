import os
import streamlit as st
from rag_chain import get_rag_response

# --- 1. PAGE SETUP & CONFIGURATION ---
st.set_page_config(
    page_title="TN Govt Schemes AI Portal",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. PREMIUM BRANDING CUSTOM CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
        background-color: #F8FAFC;
    }
    .main-header {
        background: linear-gradient(135deg, #065F46 0%, #047857 100%);
        color: white;
        padding: 2.5rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    .kural-box {
        background-color: #FFFBEB;
        border-left: 5px solid #D97706;
        padding: 1.5rem;
        border-radius: 8px;
        margin-bottom: 2rem;
        font-style: italic;
    }
    .sidebar-title {
        color: #065F46;
        font-weight: 700;
        font-size: 1.2rem;
        margin-bottom: 1rem;
    }
    .footer {
        text-align: center;
        margin-top: 5rem;
        color: #9CA3AF;
        font-size: 0.85rem;
    }
    </style>
""", unsafe_allow_html=True)

# --- 3. SIDEBAR WITH OFFICIAL IMAGES & METRICS ---
with st.sidebar:
    # Handle the State Emblem
    logo_path = os.path.join("images", "tn_logo.png")
    if os.path.exists(logo_path):
        st.image(logo_path, width=120)
    else:
        st.warning("⚠️ Put 'tn_logo.png' inside your images folder")
        
    st.markdown("<div class='sidebar-title'>Social Welfare Directory</div>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Handle the Leader Image
    cm_path = os.path.join("images", "cm_photo.png")
    if os.path.exists(cm_path):
        st.image(cm_path, caption="Hon'ble Chief Minister of Tamil Nadu", use_container_width=True)
    
    st.markdown("### 🛠️ Architecture Stack")
    st.info("**Framework:** LangChain\n\n**Vector DB:** FAISS Index\n\n**LLM Engine:** GPT-4o-Mini")
    st.caption("Presentation Build • June 2026")

# --- 4. HERO SECTION ---
st.markdown("""
    <div class='main-header'>
        <h1 style='margin:0; font-size: 2.5rem; font-weight:700;'>தமிழ்நாடு அரசு — AI Scheme Portal</h1>
        <p style='margin:0.5rem 0 0 0; opacity:0.9; font-size:1.1rem;'>
            Automated semantic retrieval pipeline accessing official Social Welfare program registries.
        </p>
    </div>
""", unsafe_allow_html=True)

# --- 5. THE SACRED THIRUKKURAL BANNER ---
st.markdown("""
    <div class='kural-box'>
        <b style='color: #B45309; font-size: 1.1rem;'>திருக்குறள் (Thirukkural):</b><br>
        "முறைசெய்து காப்பாற்றும் மன்னவன் மக்கட்கு<br>
        இறையென்று வைக்கப் படும்." (குறள் 388)<br>
        <span style='color: #4B5563; font-size: 0.9rem; display:block; margin-top:0.5rem;'>
            <i>Meaning: The ruler who guards and maintains justice for their citizens will be regarded as a divine guardian.</i>
        </span>
    </div>
""", unsafe_allow_html=True)

# --- 6. INTERACTIVE CHAT ENGINE ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Welcome. I have indexed the active Tamil Nadu Welfare scheme data records via FAISS. Ask me any question regarding criteria or department services."}
    ]

# Display historical messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Process user interaction
if user_query := st.chat_input("e.g., What are the main social welfare programs listed?"):
    with st.chat_message("user"):
        st.markdown(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    with st.chat_message("assistant"):
        with st.spinner("Querying FAISS vector index & generating response..."):
            try:
                answer, sources = get_rag_response(user_query)
                st.markdown(answer)
                
                if sources:
                    with st.expander("🔍 Evaluator Inspection Panel (Source Chunks)"):
                        for idx, doc in enumerate(sources):
                            st.caption(f"**Vector Database Snippet #{idx+1}:**")
                            st.info(doc.page_content)
            except Exception as e:
                answer = "Error accessing context matching layer."
                st.error(answer)
                st.write(f"Details: {e}")
                
    st.session_state.messages.append({"role": "assistant", "content": answer})

# --- 7. FOOTER ---
st.markdown("<div class='footer'>Designed for Academic Excellence • 2026 State Governance AI Initiative</div>", unsafe_allow_html=True)