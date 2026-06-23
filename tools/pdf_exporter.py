import os
import re
from fpdf import FPDF

FONT_REGULAR = r"C:\Windows\Fonts\arial.ttf"
FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"


def clean_text(text):
    if not text:
        return "N/A"
    text = str(text)
    text = text.replace("*" * 10, "").replace("-" * 10, "").replace("_" * 10, "")
    # Safety net: force a break inside any unbroken token over 40 chars (e.g. a stray URL)
    text = re.sub(r'(\S{40})(?=\S)', r'\1 ', text)
    return text


def safe_multi_cell(pdf, h, text, fallback="[This content could not be rendered]", label=""):
    pdf.set_x(pdf.l_margin)
    try:
        pdf.multi_cell(0, h, text)
    except Exception as e:
        print(f"[PDF EXPORT DEBUG] Failed on '{label}': {e}")
        print(f"[PDF EXPORT DEBUG] Text that failed: {repr(text)}")
        pdf.set_x(pdf.l_margin)
        pdf.ln(2)
        pdf.multi_cell(0, h, fallback)


def export_report_to_pdf(data: dict, filename="market_report.pdf") -> str:
    pdf = FPDF()
    pdf.add_font("Arial", "", FONT_REGULAR)
    pdf.add_font("Arial", "B", FONT_BOLD)
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Arial", "B", size=16)
    title = clean_text(data.get("title", "Market Intelligence Report"))
    safe_multi_cell(pdf, 10, title, label="title")
    pdf.ln(5)

    sections = {
        "Executive Summary": "executive_summary",
        "Company Overview": "company_overview",
        "Financial Analysis": "financial_analysis",
        "Market Sentiment": "market_sentiment",
        "Analyst Recommendation": "analyst_recommendation"
    }

    for heading, key in sections.items():
        content = data.get(key)
        if content:
            pdf.set_font("Arial", "B", size=12)
            safe_multi_cell(pdf, 10, clean_text(heading), label=f"{heading} (heading)")
            pdf.set_font("Arial", "", size=11)
            cleaned = clean_text(content)
            safe_multi_cell(pdf, 8, cleaned, label=heading)
            pdf.ln(3)

    list_sections = {
        "Key Risks": "key_risks",
        "Key Opportunities": "key_opportunities"
    }

    for heading, key in list_sections.items():
        items = data.get(key, [])
        if items and isinstance(items, list):
            pdf.set_font("Arial", "B", size=12)
            safe_multi_cell(pdf, 10, clean_text(heading), label=f"{heading} (heading)")
            pdf.set_font("Arial", "", size=11)
            for i, item in enumerate(items):
                cleaned_item = clean_text(item)
                safe_multi_cell(pdf, 8, f"- {cleaned_item}", label=f"{heading} item {i}")
            pdf.ln(3)

    os.makedirs("exports", exist_ok=True)
    filepath = os.path.join("exports", filename)
    pdf.output(filepath)

    return filepath