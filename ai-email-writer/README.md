# AI Essay Writer

An intelligent essay composition tool powered by LangGraph, Groq LLM, and Tavily search API. Uses multi-agent workflow for planning, research, writing, and iterative refinement.

## Features

- 🤖 Multi-agent essay generation workflow
- 📋 Automatic outline/planning
- 🔍 Web research integration via Tavily
- ✏️ Iterative refinement with critique
- 🚀 Fast processing with Groq LLM
- 💾 Memory checkpointer for state management

## Workflow

1. **Planner** - Creates an essay outline
2. **Research (Plan)** - Gathers relevant information based on topic
3. **Writer** - Generates initial draft using research
4. **Reflection** - Provides detailed critique
5. **Research (Critique)** - Gathers additional information based on feedback
6. **Iterate** - Refines essay based on critique (up to max revisions)

## Setup

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv env
   source env/Scripts/activate  # On Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file and add your API keys:
   ```
   GROQ_API_KEY=your_groq_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

## Running the App

```bash
streamlit run app.py
```

## Project Structure

- `app.py` - Main Streamlit application
- `graph/` - LangGraph workflow components
  - `builder.py` - Graph construction and compilation
  - `state.py` - AgentState TypedDict definition
  - `nodes.py` - All graph node functions
  - `prompts.py` - LLM system and user prompts
- `services/` - External service integrations
  - `llm.py` - ChatGroq LLM setup and initialization
  - `tavily_service.py` - Web search API wrapper
- `utils/` - Utility functions
  - `helpers.py` - Helper functions
- `assets/` - Static assets
- `requirements.txt` - Python dependencies
- `.env` - Environment variables (API keys)

## API Keys

Get your API keys from:
- **Groq**: https://console.groq.com
- **Tavily**: https://app.tavily.com

## License

MIT
