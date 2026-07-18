from src.agents.graph import run_agent

questions = [
    "What programming languages does the candidate know?",
    "Does the candidate have Java experience? How many years?",
    "Give me an overview of the candidate's profile.",
    "Does the candidate know Kubernetes?",
]

for question in questions:
    print(f"Q: {question}")
    print(f"A: {run_agent(question)}")
    print()