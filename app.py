import streamlit as st
import json
import os
import sys


sys.path.append(os.path.join(os.path.dirname(__file__), "scripts"))

from scripts.extract_demo import extract_demo_data
from scripts.generate_agent import generate_agent_spec
from scripts.update_onboarding import apply_onboarding_updates
from scripts.utils import save_json, generate_changelog



st.set_page_config(
    page_title="Clara AI Voice Agent Builder",
    layout="wide"
)



st.markdown("""
<style>

.main {
    background-color: #eaf3ff;
}

.main-title {
    font-size: 42px;
    font-weight: 700;
    color: #1e3a8a;
    text-align: center;
    margin-bottom: 25px;
}

.section-box {
    background-color: white;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #dbeafe;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.05);
    margin-bottom: 25px;
}

.section-title {
    font-size: 26px;
    font-weight: 600;
    color: #2563eb;
    margin-bottom: 15px;
}

button[kind="primary"] {
    background-color: #2563eb;
    color: white;
}

</style>
""", unsafe_allow_html=True)


st.markdown('<div class="main-title">Clara AI Voice Agent Builder</div>', unsafe_allow_html=True)


col1, col2 = st.columns(2)


with col1:

    st.markdown('<div class="section-box">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Step 1 — Demo Call Transcript</div>', unsafe_allow_html=True)

    demo_text = st.text_area("Paste Demo Transcript")

    account_id = st.text_input("Account ID", "demo_1")

    if st.button("Generate Agent v1"):

        account = extract_demo_data(demo_text, account_id)
        agent = generate_agent_spec(account, "v1")

        output_folder = f"outputs/accounts/{account_id}/v1"

        save_json(f"{output_folder}/memo.json", account)
        save_json(f"{output_folder}/agent.json", agent)

        st.success("Agent v1 Generated")

        st.subheader("Account Memo")
        st.json(account)

        st.subheader("Agent Spec")
        st.json(agent)

    st.markdown('</div>', unsafe_allow_html=True)



with col2:

    st.markdown('<div class="section-box">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Step 2 — Onboarding Transcript</div>', unsafe_allow_html=True)

    onboarding_text = st.text_area("Paste Onboarding Transcript")

    if st.button("Generate Agent v2"):

        v1_path = f"outputs/accounts/{account_id}/v1/memo.json"

        with open(v1_path) as f:
            v1_account = json.load(f)

        v2_account = apply_onboarding_updates(v1_account, onboarding_text)

        agent_v2 = generate_agent_spec(v2_account, "v2")

        output_folder = f"outputs/accounts/{account_id}/v2"

        save_json(f"{output_folder}/memo.json", v2_account)
        save_json(f"{output_folder}/agent.json", agent_v2)

        changelog = generate_changelog(v1_account, v2_account)

        st.success("Agent v2 Generated")

        st.subheader("Updated Memo")
        st.json(v2_account)

        st.subheader("Agent Spec v2")
        st.json(agent_v2)

        st.subheader("Changelog")
        st.code(changelog)

    st.markdown('</div>', unsafe_allow_html=True)