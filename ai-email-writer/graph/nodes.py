from typing import List
from pydantic import BaseModel
from graph.state import AgentState
from graph.prompts import (
    PLAN_PROMPT,
    WRITER_PROMPT,
    REFLECTION_PROMPT,
    RESEARCH_PLAN_PROMPT,
    RESEARCH_CRITIQUE_PROMPT
)
from services.llm import get_model
from services.tavily_service import search_tavily


class Queries(BaseModel):
    """Model for structured query output."""
    queries: List[str]


client, model_name = get_model()


def plan_node(state: AgentState) -> dict:
    """Generate essay plan/outline."""
    prompt = f"{PLAN_PROMPT}\n\nTask: {state['task']}"

    response = client.models.generate_content(
        model=model_name,
        contents=[{"role": "user", "parts": [{"text": prompt}]}]
    )
    return {"plan": response.text}


def research_plan_node(state: AgentState) -> dict:
    """Research and gather content for the initial plan."""
    prompt = f"{RESEARCH_PLAN_PROMPT}\n\nTask: {state['task']}"

    response = client.models.generate_content(
        model=model_name,
        contents=[{"role": "user", "parts": [{"text": prompt}]}]
    )

    # Parse the response to extract queries (simplified approach)
    content = response.text
    queries = []
    for line in content.split('\n'):
        line = line.strip()
        if line and not line.startswith('#') and len(line) > 5:
            queries.append(line[:100])  # Limit query length

    # Limit to 3 queries max
    queries = queries[:3]

    content_list = state.get('content') or []
    for q in queries:
        results = search_tavily(query=q, max_results=2)
        content_list.extend(results)
    return {"content": content_list}


def generation_node(state: AgentState) -> dict:
    """Generate the essay draft."""
    content = "\n\n".join(state.get('content') or [])
    prompt = WRITER_PROMPT.format(content=content)
    full_prompt = f"{prompt}\n\nTask: {state['task']}\n\nPlan: {state['plan']}"

    response = client.models.generate_content(
        model=model_name,
        contents=[{"role": "user", "parts": [{"text": full_prompt}]}]
    )
    return {
        "draft": response.text,
        "revision_number": state.get("revision_number", 1) + 1
    }


def reflection_node(state: AgentState) -> dict:
    """Generate critique of the essay."""
    prompt = f"{REFLECTION_PROMPT}\n\nEssay: {state['draft']}"

    response = client.models.generate_content(
        model=model_name,
        contents=[{"role": "user", "parts": [{"text": prompt}]}]
    )
    return {"critique": response.text}


def research_critique_node(state: AgentState) -> dict:
    """Research and gather content based on critique."""
    prompt = f"{RESEARCH_CRITIQUE_PROMPT}\n\nCritique: {state['critique']}"

    response = client.models.generate_content(
        model=model_name,
        contents=[{"role": "user", "parts": [{"text": prompt}]}]
    )

    # Parse the response to extract queries (simplified approach)
    content = response.text
    queries = []
    for line in content.split('\n'):
        line = line.strip()
        if line and not line.startswith('#') and len(line) > 5:
            queries.append(line[:100])  # Limit query length

    # Limit to 3 queries max
    queries = queries[:3]

    content_list = state.get('content') or []
    for q in queries:
        results = search_tavily(query=q, max_results=2)
        content_list.extend(results)
    return {"content": content_list}
