import streamlit as st
from graph.builder import create_writer_graph


def main():
    st.set_page_config(page_title="AI Essay Writer", layout="wide")
    st.title("📝 AI Essay Writer")
    st.markdown("Generate well-researched essays with iterative refinement using AI agents.")
    
    if "graph" not in st.session_state:
        st.session_state.graph = create_writer_graph()
    
    with st.sidebar:
        st.header("⚙️ Settings")
        max_revisions = st.slider("Max Revisions", 1, 5, 2)
        st.markdown("---")
        st.markdown("### How it works:")
        st.markdown(
            "1. **Planner** - Creates an outline\n"
            "2. **Research** - Gathers relevant information\n"
            "3. **Writer** - Generates initial draft\n"
            "4. **Reflection** - Provides critique\n"
            "5. **Iterate** - Refines based on feedback"
        )
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("✏️ Input")
        task = st.text_area(
            "Essay Topic/Task",
            placeholder="E.g., What is the difference between langchain and langsmith?",
            height=150,
        )
    
    with col2:
        st.subheader("📄 Output")
        output_container = st.empty()
    
    if st.button("🚀 Generate Essay", use_container_width=True):
        if not task.strip():
            st.error("Please enter an essay topic.")
        else:
            with st.spinner("Generating essay with AI agents..."):
                try:
                    thread = {"configurable": {"thread_id": "1"}}
                    all_steps = []
                    for step in st.session_state.graph.stream(
                        {
                            "task": task,
                            "max_revisions": max_revisions,
                            "revision_number": 1,
                            "plan": "",
                            "draft": "",
                            "critique": "",
                            "content": [],
                        },
                        thread,
                    ):
                        all_steps.append(step)

                    if all_steps:
                        final_state = {}
                        for step in all_steps:
                            if isinstance(step, dict):
                                for node_data in step.values():
                                    if isinstance(node_data, dict):
                                        final_state.update(node_data)

                        if final_state:
                            with output_container.container():
                                st.success("✅ Essay generation complete!")
                                tab1, tab2, tab3 = st.tabs(
                                    ["📖 Final Essay", "📋 Plan", "💬 Critique"]
                                )
                                with tab1:
                                    st.text_area(
                                        "Final Essay",
                                        value=final_state.get("draft", ""),
                                        height=300,
                                    )
                                with tab2:
                                    st.text_area(
                                        "Plan",
                                        value=final_state.get("plan", ""),
                                        height=200,
                                    )
                                with tab3:
                                    st.text_area(
                                        "Critique",
                                        value=final_state.get("critique", ""),
                                        height=200,
                                    )
                except Exception as e:
                    st.error(f"Error generating essay: {str(e)}")
                    st.exception(e)


if __name__ == "__main__":
    main()
