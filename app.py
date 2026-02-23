# ===============================
# app.py — AI Personalized Knowledge Mapper (Simplified Text Version)
# ===============================

import warnings
warnings.filterwarnings("ignore")

import re
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from fpdf import FPDF

from src.core.planner import KnowledgeMappingAgent
from src.utils.logger import get_logger

# -------------------------------
# Logger
# -------------------------------
logger = get_logger(__name__)

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="AI Personalized Knowledge Mapper",
    layout="wide"
)

st.title("🧠 AI Personalized Knowledge Mapper")
st.caption(
    "Generate structured, complete knowledge content per topic and subtopic."
)

# -------------------------------
# Session State
# -------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------
# Icon Mapping
# -------------------------------
ICON_MAP = {
    "definition": "📘",
    "applications": "⚙️",
    "advantages": "✅",
    "disadvantages": "❌",
    "examples": "💡",
    "working": "🔄",
    "process": "➡️",
    "concept": "🧠",
    "ethics": "⚖️"
}

def apply_icons(text: str) -> str:
    for key, icon in ICON_MAP.items():
        text = re.sub(rf"\b{key}\b", f"{icon} {key.capitalize()}", text, flags=re.IGNORECASE)
    return text

# -------------------------------
# PDF Generator (Emoji-safe)
# -------------------------------
def generate_pdf(text: str) -> bytes:
    text = re.sub(r"[^\x00-\x7F]+", "", text)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=11)

    for line in text.split("\n"):
        pdf.multi_cell(0, 8, line)

    return pdf.output(dest="S").encode("latin-1")

# -------------------------------
# Depth-based content limiter
# -------------------------------
def apply_depth_limit(text: str, depth: str) -> str:
    lines = text.split("\n")
    if depth.lower() == "basic":
        return "\n".join(lines[:12])  # Basic: ~12 points
    elif depth.lower() == "intermediate":
        return "\n".join(lines[:20])  # Intermediate: ~20 points
    else:  # Advanced
        return "\n".join(lines)       # Full output

# -------------------------------
# Generate Subtopic Content with Format
# -------------------------------
def expand_subtopic(agent, topic, subtopic, depth, output_format="Key Points"):
    """
    Generates complete, depth-based knowledge for a subtopic
    with selected output format.
    """
    result = agent.create_knowledge_map(
        topic=f"{topic} - {subtopic}",
        subtopics=None,
        depth=depth,
        output_format=output_format.lower()  # adapt to agent
    )

    # Depth-based limiting for Key Points and Short Notes
    if output_format in ["Key Points", "Short Notes"]:
        result = apply_depth_limit(result, depth)

        # Ensure minimum content
        if len(result.split("\n")) < 8 and depth.lower() != "advanced":
            continuation = agent.create_knowledge_map(
                topic=f"{topic} - {subtopic} (continue)",
                subtopics=None,
                depth=depth,
                output_format=output_format.lower()
            )
            result += "\n" + apply_depth_limit(continuation, depth)

    return result

# -------------------------------
# Input Form
# -------------------------------
with st.form("knowledge_form"):
    topic = st.text_input("📘 Main Topic")
    subtopics = st.text_input(
        "🧩 Subtopics (comma-separated)",
        placeholder="definition, advantages, applications, disadvantages, ethics"
    )
    depth = st.selectbox("🔍 Depth Level", ["Basic", "Intermediate", "Advanced"])
    output_format = st.selectbox(
        "🗺️ Output Format",
        ["Key Points", "Paragraph", "Short Notes"]
    )
    submitted = st.form_submit_button("✨ Generate Knowledge Map")

# -------------------------------
# Handle Submission
# -------------------------------
if submitted and topic:
    agent = KnowledgeMappingAgent()
    subtopic_list = [s.strip() for s in subtopics.split(",")] if subtopics else []

    all_content = ""
    for sub in subtopic_list:
        sub_text = expand_subtopic(agent, topic, sub, depth.lower(), output_format)
        sub_text = apply_icons(sub_text)
        all_content += f"## 📌 {sub.capitalize()}\n\n{sub_text}\n\n"

    st.markdown(all_content)

    # Save to history
    st.session_state.history.append({
        "topic": topic,
        "depth": depth,
        "format": output_format,
        "content": all_content
    })

    # Downloads
    st.download_button(
        "📄 Download Markdown",
        data=all_content,
        file_name=f"{topic.replace(' ', '_')}.md",
        mime="text/markdown"
    )

    st.download_button(
        "📕 Download PDF",
        data=generate_pdf(all_content),
        file_name=f"{topic.replace(' ', '_')}.pdf",
        mime="application/pdf"
    )

# -------------------------------
# Sidebar: History
# -------------------------------
st.sidebar.title("🕘 Topic History")

if st.session_state.history:
    for i, item in enumerate(reversed(st.session_state.history)):
        with st.sidebar.expander(f"{i+1}. {item['topic']}"):
            st.markdown(item["content"])
else:
    st.sidebar.info("No history yet.")