import streamlit as st

from schemas import UserQuery
from memory import MemoryStore
from perception import PerceptionLayer
from decision import DecisionLayer
from action import ActionLayer

st.set_page_config(
    page_title="Career Transition Agent",
    layout="wide"
)

st.title("🚀 Career Transition Agent")
st.caption("Perception → Decision → Action → Memory")

query_text = st.text_area(
    "Enter your query",
    value="What should I learn next? I am a Java developer and want GenAI."
)

if st.button("Run Agent"):

    memory = MemoryStore()
    perception = PerceptionLayer()
    decision = DecisionLayer()
    action = ActionLayer()

    query = UserQuery(text=query_text)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🧠 Memory Layer")

        completed_skills = memory.recall("completed_skills") or []

        st.write("Known Skills:")
        st.json(completed_skills)

    with col2:
        st.subheader("👁️ Perception Layer")

        intent = perception.analyze(query)

        st.json(intent.model_dump())

    st.divider()

    st.subheader("📋 Decision Layer")

    plan = decision.create_plan(
        intent,
        completed_skills
    )

    plan_data = []

    for step in plan.steps:
        plan_data.append(
            {
                "step": step.name,
                "description": step.description
            }
        )

    st.json(plan_data)

    st.divider()

    st.subheader("⚡ Action Layer")

    roadmap = []

    for step in plan.steps:

        result = action.execute(step)

        with st.expander(f"Step: {step.name}"):

            st.success("Completed")

            st.write(result.observation)

        roadmap.append(result.observation)

    st.divider()

    st.subheader("🎯 Final Roadmap")

    for item in roadmap:
        st.markdown(f"- {item}")