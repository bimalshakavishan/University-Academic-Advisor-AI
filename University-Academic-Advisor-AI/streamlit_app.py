import streamlit as st

from agents.router import RouterAgent
from agents.planner import PlannerAgent
from agents.retriever import RetrieverAgent
from agents.advisor import AdvisorAgent
from agents.reflection import ReflectionAgent

st.set_page_config(
    page_title="University Academic Advisor AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 University Academic Advisor AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask your academic question...")

if question:

    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    # Agents
    router = RouterAgent()
    planner = PlannerAgent()
    retriever = RetrieverAgent()
    advisor = AdvisorAgent()
    reflection = ReflectionAgent()

    route = router.route(question)

    if route == "retrieve":
        context = retriever.search(question)
    else:
        context = ""

    plan = planner.create_plan(question)

    answer = advisor.answer(
        question=question,
        context=context,
        plan=plan
    )

    review = reflection.review_response(answer)

    final_answer = f"""{answer}

---
**Review**

{review}
"""

    with st.chat_message("assistant"):
        st.markdown(final_answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": final_answer
        }
    )