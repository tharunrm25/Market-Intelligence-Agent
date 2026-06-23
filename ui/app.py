import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from pipeline.orchestrator import Orchestrator
from tools.pdf_exporter import export_report_to_pdf
from ui.components import render_financial_metrics, render_article_card, render_sentiment_badge
from datetime import datetime
import re
from tools.email_sender import send_report_email
def sanitize_filename(name: str) -> str:
    # Strip characters that are illegal in Windows/Mac/Linux filenames
    name = re.sub(r'[\\/*?:"<>|]', "", name)
    return name.strip() or "report"

st.set_page_config(page_title="Market Intelligence Agent", layout="wide")

if "results" not in st.session_state:
    st.session_state.results = None

st.title("Market Intelligence Agent")

with st.sidebar:
    st.header("Monitoring")
    st.write(f"Last check: {datetime.now().strftime('%H:%M:%S')}")
    if st.button("Run Monitor Now"):
        st.info("Triggering monitor job in background...")
        # Integrates with local_scheduler if triggered via CLI.

query = st.text_input("Enter a company to analyse (e.g. 'Analyse Infosys')")
recipient_email = st.text_input("Send automated report to:", value="your_actual_email@gmail.com")

if st.button("Analyse") and query:
    with st.spinner("Running agents..."):
        orchestrator = Orchestrator()
        results = orchestrator.run_query_sync(query)
        st.session_state.results = results

        pdf_path = export_report_to_pdf(results)

        with st.spinner("Dispatching automated email..."):
            subject = f"Market Analysis: {results.get('company_name', 'Report')}"
            success = send_report_email(subject, results, pdf_path, recipient_email)
            
            if success:
                st.success(f"Report successfully generated and emailed to {recipient_email}!")
            else:
                st.error("Report generated, but email failed to send. Check your .env credentials.")

import re

def sanitize_filename(name: str) -> str:
    name = re.sub(r'[\\/*?:"<>|]', "", name)
    return name.strip() or "report"


if st.session_state.results:
    res = st.session_state.results
    if "error" in res:
        st.error(res["error"])
    else:
        st.title(res.get("title", "Market Intelligence Report"))

        with st.expander("Executive Summary", expanded=True):
            st.write(res.get("executive_summary", "Not available."))

        with st.expander("Company Overview", expanded=True):
            st.write(res.get("company_overview", "Not available."))

        with st.expander("Financial Analysis", expanded=True):
            st.write(res.get("financial_analysis", "Financial data not available."))

        with st.expander("Market Sentiment", expanded=True):
            st.write(res.get("market_sentiment", "Not available."))

        with st.expander("Risks & Opportunities", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Key Risks**")
                for risk in res.get("key_risks", []):
                    st.markdown(f"- {risk}")
            with col2:
                st.markdown("**Key Opportunities**")
                for opp in res.get("key_opportunities", []):
                    st.markdown(f"- {opp}")

        st.markdown(f"### Recommendation: {res.get('analyst_recommendation', 'N/A')}")

        with st.expander("Full Report (Markdown)", expanded=False):
            st.markdown(res.get("report_markdown", "No report available."))

        # PDF Download
        try:
            pdf_path = export_report_to_pdf(res)
        except Exception as e:
            pdf_path = None
            st.warning(f"PDF generation failed: {e}")

        if pdf_path:
            safe_title = sanitize_filename(res.get('title', 'report'))
            with open(pdf_path, "rb") as pdf_file:
                st.download_button(
                    label="Download PDF",
                    data=pdf_file,
                    file_name=f"{safe_title}.pdf",
                    mime="application/pdf"
                )