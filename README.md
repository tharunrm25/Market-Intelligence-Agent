# 📈 Autonomous Market Intelligence Agent

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![Framework](https://img.shields.io/badge/Google_ADK-2.0-orange)
![LLM](https://img.shields.io/badge/LLM-Gemini_2.5_Flash-green)
![UI](https://img.shields.io/badge/UI-Streamlit-red)

An enterprise-grade, multi-agent AI system built to autonomously research, synthesize, and distribute financial market intelligence. Powered by **Google ADK 2.0** and **Gemini 2.5 Flash**, this application orchestrates a team of specialized AI agents to gather real-time web intelligence, fetch live stock market data, generate sanitized PDF reports, and deliver them via automated email.

## ✨ Key Features

* **🧠 Multi-Agent Architecture:** Utilizes Google ADK 2.0's native sub-agent delegation to split complex tasks among specialized AI personas.
* **🛡️ Fault-Tolerant Data Pipelining:** Employs strict-yet-flexible **Pydantic** schemas. If third-party APIs (like Finnhub) fail or return partial data, the agents degrade gracefully instead of crashing, ensuring a report is always generated.
* **📊 Interactive Dashboard:** A sleek, real-time **Streamlit** UI that visually breaks down qualitative themes, quantitative financial metrics, and the full text report.
* **📄 AI-Safe PDF Generation:** Features a robust custom `fpdf` pipeline that automatically sanitizes unpredictable LLM-generated markdown (e.g., unbroken divider lines, emojis) to prevent rendering engine crashes.
* **✉️ Autonomous Email Delivery:** Integrates native SMTP automation to instantly deliver the executive summary and attached PDF report to the user's inbox with zero extra clicks.
* **⏱️ Background Monitoring:** Includes a localized `APScheduler` task runner for continuous background stock monitoring.

## 🏗️ Agent Architecture

The system utilizes a hierarchical graph workflow. A Root Agent receives the user query and routes tasks to specialized sub-agents.

```mermaid
graph TD
    User([User Input via Streamlit]) --> Orchestrator[ADK 2.0 Runner & Session Service]
    Orchestrator --> Root[Root Agent]
    
    Root -->|Delegates| Research[Research Agent]
    Root -->|Delegates| Financial[Financial Agent]
    
    Research -->|Web Scraping & Sentiment| Synthesis[Synthesis Agent]
    Financial -->|Finnhub API Metrics| Synthesis
    
    Synthesis -->|Markdown Report| Orchestrator
    Orchestrator --> UI[Streamlit Dashboard]
    UI --> PDF[PDF Exporter]
    PDF --> Email[SMTP Email Sender]
