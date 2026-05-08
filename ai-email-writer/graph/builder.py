from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from graph.state import AgentState
from graph.nodes import (
    plan_node,
    research_plan_node,
    generation_node,
    reflection_node,
    research_critique_node
)


def should_continue(state: AgentState):
    """Determine if we should continue revising or end."""
    if state["revision_number"] > state["max_revisions"]:
        return END
    return "reflect"


def create_writer_graph():
    """Create and compile the essay writer workflow graph."""
    
    builder = StateGraph(AgentState)
    
    # Add nodes
    builder.add_node("planner", plan_node)
    builder.add_node("research_plan", research_plan_node)
    builder.add_node("generate", generation_node)
    builder.add_node("reflect", reflection_node)
    builder.add_node("research_critique", research_critique_node)
    
    # Set entry point
    builder.set_entry_point("planner")
    
    # Add edges
    builder.add_edge("planner", "research_plan")
    builder.add_edge("research_plan", "generate")
    
    builder.add_conditional_edges(
        "generate",
        should_continue,
        {END: END, "reflect": "reflect"}
    )
    
    builder.add_edge("reflect", "research_critique")
    builder.add_edge("research_critique", "generate")
    
    # Compile with memory checkpointer
    memory = MemorySaver()
    return builder.compile(checkpointer=memory)
