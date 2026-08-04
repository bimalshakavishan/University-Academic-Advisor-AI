from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.planner import PlannerAgent
from agents.retriever import RetrieverAgent
from agents.advisor import AdvisorAgent
from agents.reflection import ReflectionAgent


class GraphState(TypedDict):
    question: str
    plan: dict
    context: str
    answer: str
    review: str


planner = PlannerAgent()
retriever = RetrieverAgent()
advisor = AdvisorAgent()
reflection = ReflectionAgent()


def planner_node(state):
    plan = planner.create_plan(state["question"])
    return {"plan": plan}


def retriever_node(state):
    context = retriever.search(state["question"])
    return {"context": context}


def advisor_node(state):
    answer = advisor.generate_advice(
        state["question"],
        state["context"]
    )
    return {"answer": answer}


def reflection_node(state):
    review = reflection.review_response(
        state["answer"]
    )
    return {"review": review}


workflow = StateGraph(GraphState)

workflow.add_node("planner", planner_node)
workflow.add_node("retriever", retriever_node)
workflow.add_node("advisor", advisor_node)
workflow.add_node("reflection", reflection_node)

workflow.add_edge(START, "planner")
workflow.add_edge("planner", "retriever")
workflow.add_edge("retriever", "advisor")
workflow.add_edge("advisor", "reflection")
workflow.add_edge("reflection", END)

graph = workflow.compile()