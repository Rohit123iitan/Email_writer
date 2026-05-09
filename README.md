<div align="center">

# 📝 AI Essay Writer

**An intelligent multi-agent essay generation system powered by LangGraph**

Generate well-researched essays through planning, web research, writing, critique,  
and iterative refinement using Groq LLM and Tavily Search API.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_Workflows-black)](https://www.langchain.com/langgraph)
[![Groq](https://img.shields.io/badge/LLM-Groq-orange)](https://console.groq.com/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Tavily](https://img.shields.io/badge/Search-Tavily-blue)](https://tavily.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

![AI Essay Writer Screenshot](assets/Screenshot.png)

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [Usage](#usage)
- [How the Workflow Works](#how-the-workflow-works)
- [Troubleshooting](#troubleshooting)
- [Tech Stack](#tech-stack)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

---

# Overview

AI Essay Writer is a production-ready AI-powered essay generation system that uses a collaborative multi-agent workflow to produce structured, research-backed essays.

Instead of generating content in a single step, the application separates the writing pipeline into specialized AI agents responsible for:

- Essay planning
- Web research
- Draft generation
- Reflection and critique
- Iterative refinement

Built with LangGraph orchestration, Groq LLM inference, and Tavily search integration, the system mimics a real editorial process while maintaining fast generation speed and contextual accuracy.

---

## Features

| Feature | Detail |
|---|---|
| Multi-agent workflow | Planner, Researcher, Writer, Critic, and Refiner agents |
| Essay planning | Automatically generates structured essay outlines |
| Web research integration | Uses Tavily Search API for contextual information gathering |
| Iterative refinement | Improves essay quality through critique loops |
| Reflection agent | Evaluates structure, clarity, coherence, and depth |
| Adjustable revisions | User-controlled refinement iterations |
| Stateful execution | LangGraph checkpointing and workflow state management |
| Fast inference | Powered by Groq LLM for low-latency generation |
| Streamlit UI | Interactive and minimal frontend interface |
| Transparent outputs | Separate tabs for Final Essay, Plan, and Critique |

---

## 🏗️ Architecture

```text
                     ┌─────────────────────────────┐
                     │         User Input          │
                     │      Essay Topic/Task       │
                     └──────────────┬──────────────┘
                                    │
                                    ▼
                     ┌─────────────────────────────┐
                     │        Planner Agent        │
                     │   Generates essay outline   │
                     └──────────────┬──────────────┘
                                    │
                                    ▼
                     ┌─────────────────────────────┐
                     │      Research Agent         │
                     │   Tavily web information    │
                     └──────────────┬──────────────┘
                                    │
                                    ▼
                     ┌─────────────────────────────┐
                     │        Writer Agent         │
                     │   Generates initial draft   │
                     └──────────────┬──────────────┘
                                    │
                                    ▼
                     ┌─────────────────────────────┐
                     │      Reflection Agent       │
                     │   Critiques essay quality   │
                     └──────────────┬──────────────┘
                                    │
                                    ▼
                     ┌─────────────────────────────┐
                     │   Additional Research       │
                     │ Based on critique feedback  │
                     └──────────────┬──────────────┘
                                    │
                                    ▼
                     ┌─────────────────────────────┐
                     │      Refinement Loop        │
                     │  Revises essay iteratively  │
                     └──────────────┬──────────────┘
                                    │
                                    ▼
                     ┌─────────────────────────────┐
                     │         Final Essay         │
                     └─────────────────────────────┘
```

---

## 📁 Project Structure

```text
AI-Essay-Writer/
├── app.py                     # Main Streamlit application
│
├── graph/
│   ├── builder.py             # Graph construction and compilation
│   ├── state.py               # AgentState TypedDict definition
│   ├── nodes.py               # All graph node functions
│   └── prompts.py             # LLM system and user prompts
│
├── services/
│   ├── llm.py                 # Groq LLM setup and initialization
│   └── tavily_service.py      # Tavily search API wrapper
│
├── utils/
│   └── helpers.py             # Utility/helper functions
│
├── assets/                    # Static assets
│
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ Setup

## Prerequisites

- Python 3.10 or higher
- Groq API Key
- Tavily API Key

---

## 1. Clone the repository

```bash
git clone <your-repository-url>
cd AI-Essay-Writer
```

---

## 2. Create a virtual environment

```bash
python -m venv env

# Windows
env\Scripts\activate

# macOS / Linux
source env/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## 5. Run the application

```bash
streamlit run app.py
```

The application will start locally at:

```text
http://localhost:8501
```

---

# 💬 Usage

## Generate an Essay

Enter a topic or writing task into the input box:

```text
Machine Learning vs Large Language Models
```

The system automatically:

1. Creates an outline
2. Performs web research
3. Writes the essay draft
4. Critiques the draft
5. Refines the essay iteratively

---

## Adjust Revision Count

Use the sidebar slider to control the number of refinement iterations.

```text
Min: 1 revision
Max: 5 revisions
```

Higher revisions generally improve:
- Clarity
- Structure
- Argument quality
- Depth of analysis

---

## View Intermediate Outputs

The UI includes separate tabs for:

| Tab | Purpose |
|---|---|
| Final Essay | Final refined essay |
| Plan | Essay outline and structure |
| Critique | Reflection agent feedback |

---

# 🧠 How the Workflow Works

## Planner Agent

The planner agent generates a structured essay outline including:
- Introduction
- Main arguments
- Supporting points
- Conclusion

This acts as the roadmap for downstream agents.

---

## Research Agent

The research agent queries Tavily Search API to gather relevant contextual information related to the essay topic.

The retrieved content is passed into the writing stage to improve factual grounding and topic coverage.

---

## Writer Agent

The writer agent generates the initial essay draft using:
- User topic
- Planner outline
- Research context

The generated essay focuses on:
- Readability
- Coherence
- Structure
- Content depth

---

## Reflection Agent

The reflection agent critiques the generated draft by evaluating:
- Logical flow
- Clarity
- Completeness
- Writing quality
- Argument strength

It produces actionable feedback for refinement.

---

## Refinement Loop

The refinement stage revises the essay iteratively using:
- Reflection feedback
- Additional research
- Structural improvements

Each iteration improves:
- Coherence
- Depth
- Accuracy
- Writing quality

---

# Troubleshooting

<details>
<summary><strong>Streamlit app not starting</strong></summary>

Ensure Streamlit is installed:

```bash
pip install streamlit
```

</details>

<details>
<summary><strong>API key errors</strong></summary>

Verify your `.env` file contains valid:

- `GROQ_API_KEY`
- `TAVILY_API_KEY`

</details>

<details>
<summary><strong>Tavily search not working</strong></summary>

Check:
- Internet connection
- Tavily API quota
- API key validity

</details>

<details>
<summary><strong>LangGraph import issues</strong></summary>

Reinstall dependencies:

```bash
pip install -r requirements.txt
```

</details>

<details>
<summary><strong>Weak or incomplete essay output</strong></summary>

Try:
- Increasing revision count
- Using a more detailed topic
- Improving prompt specificity

</details>

---

# Tech Stack

| Layer | Technology |
|---|---|
| Workflow orchestration | LangGraph |
| LLM inference | Groq |
| Web research | Tavily Search API |
| Frontend UI | Streamlit |
| Environment management | python-dotenv |
| Language | Python 3.10+ |

---

# Roadmap

- PDF/DOCX export
- Citation generation
- Multi-language essay support
- Streaming responses
- User authentication
- Essay history persistence
- Markdown export
- Tone/style customization

---

# Contributing

Contributions are welcome. Please open an issue first to discuss major changes.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "Add new feature"`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

Please follow the existing modular workflow structure for any new graph nodes or agents.

---

# License

```text
MIT License

Copyright (c) 2026 Akash Deep

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
```

The full license text is available in the [LICENSE](LICENSE) file.

---

# Acknowledgements

- [LangGraph](https://www.langchain.com/langgraph) — workflow orchestration framework
- [Groq](https://console.groq.com/) — ultra-fast LLM inference
- [Tavily](https://tavily.com/) — AI-focused search API
- [Streamlit](https://streamlit.io/) — rapid Python web apps
- [LangChain](https://www.langchain.com/) ecosystem

---

<div align="center">

If this project helped you, consider giving it a star ⭐

</div>