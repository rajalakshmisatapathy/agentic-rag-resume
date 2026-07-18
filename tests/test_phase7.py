from src.retrieval.retriever import retrieve_and_answer

questions = [
    "What programming languages does the candidate know?",
    "Does the candidate have Java experience? How many years?",
    "Does the candidate know Kubernetes?",
]

for question in questions:
    result = retrieve_and_answer(question)
    print(f"Q         : {result['question']}")
    print(f"Rewritten : {result['rewritten']}")
    print(f"A         : {result['answer']}")
    print(f"Grounded  : {result['reflection']['is_grounded']}")
    print(f"Confidence: {result['reflection']['confidence']}")
    print(f"Reason    : {result['reflection']['reason']}")
    print()