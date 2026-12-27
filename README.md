# 🔎 Multi-Agent Research System
Live Demo: [Try the Research Desk](https://multi-agent-research-system-sehjqtsc5jxnczmfgcu6vt.streamlit.app/)

An AI-powered research automation application that uses multiple specialized agents to search the web, extract relevant information, generate detailed research reports, and evaluate the final output.

## 🚀 Overview

The system follows a multi-agent workflow where each agent performs a specific task, making the research process more structured and efficient.

## ✨ Features

- **Web Search:** Retrieves recent and relevant information using Tavily.
- **Content Extraction:** Scrapes web pages and extracts useful information using BeautifulSoup.
- **Report Generation:** Generates structured research reports using an LLM.
- **AI Critic:** Evaluates generated reports and provides scores, strengths, and suggestions for improvement.
- **Interactive UI:** Provides a simple interface using Streamlit.
- **Report Download:** Allows users to download generated research reports.

## ⚙️ Workflow

1. **Search Agent** – Searches the web for relevant information.
2. **Reader Agent** – Extracts detailed content from selected web sources.
3. **Writer Agent** – Generates a structured research report.
4. **Critic Agent** – Reviews the report and provides feedback.

## 🛠️ Tech Stack

- **Language:** Python
- **LLM:** Groq API (GPT-OSS-120B)
- **Framework:** LangChain, LangGraph
- **Web Search:** Tavily API
- **Web Scraping:** BeautifulSoup, Requests
- **Frontend:** Streamlit
- **Environment Management:** Python Dotenv

## 🎯 Objective

To simplify web-based research by automating information gathering, content analysis, report generation, and quality evaluation through a collaborative multi-agent architecture.

## 👨‍💻 Project Status

Developed as a learning project to explore AI agents, LLM integration, tool calling, and multi-agent workflows.
