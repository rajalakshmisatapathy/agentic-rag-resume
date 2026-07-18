from src.retrieval.retriever import retrieve_and_answer


questions = [
    "What programming languages does she know?",
    "How many years of experience does she have?",
    "What is her educational background?",
]

for question in questions:
    result = retrieve_and_answer(question)
    print(f"Q: {result['question']}")
    print(f"A: {result['answer']}")
    print()