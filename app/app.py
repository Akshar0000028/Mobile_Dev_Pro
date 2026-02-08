import sys
import os
from dotenv import load_dotenv

load_dotenv()

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

import streamlit as st
from graph.workflow import build_graph


# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="MobileDevPro AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

graph = build_graph()


# ---------------- SIDEBAR ----------------
st.sidebar.title("🤖 MobileDevPro AI")
st.sidebar.caption("Universal Code Generator & Bug Fixer")

mode = st.sidebar.radio(
    "Select Mode",
    [
        "Auto (Detect Language)",
        "Generate Code",
        "Fix / Debug Code",
    ],
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
**Supported Platforms**
- Flutter / Dart
- Kotlin / Android
- Swift / iOS
- React Native
- Any language (CodeGen)
"""
)

st.sidebar.markdown("---")
st.sidebar.info("Powered by LangGraph + MCP + LLMs")


# ---------------- MAIN ----------------
st.title("🚀 MobileDevPro – AI Code Assistant")

col1, col2 = st.columns([1.2, 1])

with col1:
    st.subheader("📝 Input")
    user_input = st.text_area(
        "Enter your prompt or code",
        height=360,
        placeholder="Paste code here or describe what you want to build...",
    )

with col2:
    st.subheader("📤 Output")
    output_box = st.empty()
    status_box = st.empty()

run_btn = st.button("⚡ Run", use_container_width=True)


# ---------------- RUN ----------------
if run_btn:
    if not user_input.strip():
        st.warning("⚠️ Please enter some input.")
    else:
        # Prepare final prompt
        final_input = user_input
        if mode == "Generate Code":
            final_input = f"Generate production-ready code:\n{user_input}"
        elif mode == "Fix / Debug Code":
            final_input = f"Fix all bugs in the following code:\n{user_input}"

        with st.spinner("🤔 AI is working..."):
            try:
                result = graph.invoke({"input": final_input})

                output = result.get("output", "")
                validation = result.get("validation", "UNKNOWN")

                output_box.code(output, language="auto")

                if validation == "PASS":
                    status_box.success("✅ Validation: PASS")
                elif validation == "FAIL":
                    status_box.error("❌ Validation: FAIL")
                else:
                    status_box.info(f"ℹ️ Validation: {validation}")

            except Exception as e:
                st.error(f"🔥 Runtime error: {str(e)}")


# ---------------- FOOTER ----------------
st.markdown("---")
st.caption(
    "MobileDevPro AI • LangGraph Orchestration • MCP Static Analysis • Multi-Agent System"
)
