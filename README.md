# 🏛️ Tamil Nadu Government Schemes — AI Portal (Modern RAG Pipeline)

[![Python Version](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Framework-LangChain%20%7C%20Classic-emerald.svg)](https://github.com/langchain-ai/langchain)
[![VectorDB](https://img.shields.io/badge/Vector%20DB-FAISS-orange.svg)](https://github.com/facebookresearch/faiss)
[![Frontend](https://img.shields.io/badge/Frontend-Streamlit-red.svg)](https://streamlit.io/)

An enterprise-grade **Retrieval-Augmented Generation (RAG)** application designed to seamlessly parse, index, and query official state welfare program records from the **Tamil Nadu Government Social Welfare Directory**. 

Built with **LangChain**, **FAISS**, and **Streamlit**, this portal addresses semantic information retrieval challenges for citizens and evaluators by completely eliminating LLM hallucinations through strict context anchoring.

---

## 📌 Core Features

* **Live Web Ingestion & Smart Chunking:** Dynamically scrapes the official TN Scheme repository using `WebBaseLoader` and segments data with an optimal text-splitting overlap strategy.
* **High-Performance Vector Calculations:** Utilizes **FAISS (Facebook AI Similarity Search)** for lightning-fast localized semantic document index lookups.
* **Zero-Hallucination Guardrails:** Implements a strict system prompt instruction matrix ensuring the LLM gracefully self-corrects if a data query falls outside the official directory parameters.
* **Premium Governance UI:** Fully customized Streamlit dashboard dressed in official Tamil Nadu governance color palettes, localized cultural tokens (**Thirukkural Banner**), and real-time evaluator verification drawers.

---

## 🏗️ System Architecture

Our implementation isolates data storage pipelines from the runtime conversational layer to achieve highly decoupled, robust software design.

```text
[Target URL] ──> WebBaseLoader ──> Recursive Text Splitter ──> OpenAI Embeddings ──> FAISS Index (Stored Locally)
                                                                                            │
[User Query] ───────────────────────────> Streamlit UI ──────────────────────────> Retrieves Top Chunks
                                             │                                              │
[Final Response] <────────────────────── Chat Engine <────── GPT-4o-Mini Engine <───────────┘

