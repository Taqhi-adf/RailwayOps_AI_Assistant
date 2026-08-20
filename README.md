# 🚆 RailwayOps AI Assistant

> **Enterprise-grade, privacy-first, fully local AI Operations Assistant for Railway Networks.**  
> Powered by **Local LLMs (Ollama)**, **LangGraph**, **FAISS Vector Search**, and **Microsoft SQL Server**.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/Orchestration-LangGraph-orange.svg)](https://www.langchain.com/langgraph)
[![LLM](https://img.shields.io/badge/Local_LLM-Ollama_Qwen3-green.svg)](https://ollama.com/)
[![Database](https://img.shields.io/badge/Database-MS_SQL_Server-red.svg?logo=microsoftsqlserver&logoColor=white)](https://www.microsoft.com/sql-server)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🌟 Overview

**RailwayOps AI Assistant** is an end-to-end local artificial intelligence solution built for railway dispatchers, station master offices, and operational teams. It provides real-time operational analytics, automated Standard Operating Procedure (SOP) retrieval, active incident monitoring, and intelligent natural-language-to-SQL data querying.

### 🔒 Privacy-First & Zero Cloud Dependencies
- **100% On-Premises Ready:** Operates entirely locally via Ollama—**no external API keys (OpenAI/Anthropic)**, **no subscription quotas**, and **zero data leaks** to external clouds.
- **Air-Gapped Compatible:** Suitable for high-security enterprise environments, critical infrastructure, and private intranets.

---

## ✨ Key Features

* 📊 **Live Operations Dashboard:** Built-in Streamlit UI rendering live operational KPIs (active incidents, delay averages, total runs) and interactive Plotly station performance charts.
* 💬 **Hybrid AI Agent (LangGraph):** Intelligent dynamic routing between structured relational data (SQL Server) and unstructured operational manuals (RAG).
* 🛡️ **SQL Injection Guardrails:** Dual-layer defense mechanism combining strict regex/AST SQL AST validation with read-only database permission scoping.
* 📚 **Domain SOP RAG System:** Vectorized retrieval for railway safety protocols, signal failure handling, and delay mitigation manuals using local embeddings.
* ⚙️ **Comprehensive Health & Audit Diagnostics:** Full observability into local model state, vector store availability, SQL connectivity, and structured JSON-based security logging.

---

## 🏗️ System Architecture

```text
                               ┌─────────────────────────┐
                               │       Streamlit UI      │
                               │          app.py         │
                               └────────────┬────────────┘
                                            │
                                            ▼
                               ┌─────────────────────────┐
                               │        LangGraph        │
                               │         graph.py        │
                               └────────────┬────────────┘
                                            │
                               ┌────────────┴────────────┐
                               │                         │
                               ▼                         ▼
                     ┌──────────────────┐      ┌──────────────────┐
                     │     SQL Tool     │      │     RAG Tool     │
                     │   sql_tool.py    │      │ railway_tools.py │
                     └────────┬─────────┘      └────────┬─────────┘
                              │                         │
                              ▼                         ▼
                     ┌──────────────────┐      ┌──────────────────┐
                     │  MS SQL Server   │      │   FAISS Vector   │
                     │  (Read-Only Ops) │      │    Knowledge     │
                     └──────────────────┘      └────────┬─────────┘
                                                        │
                                                        ▼
                                               ┌──────────────────┐
                                               │Ollama Embeddings │
                                               │ nomic-embed-text │
                                               └──────────────────┘

                               ┌─────────────────────────┐
                               │       Ollama Engine     │
                               │      Qwen3 4B Model     │
                               │  http://localhost:11434 │
                               └─────────────────────────┘