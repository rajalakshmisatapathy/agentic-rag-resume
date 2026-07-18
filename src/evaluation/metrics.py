from src.retrieval.retriever import retrieve_and_answer
from src.evaluation.eval_dataset import EVAL_DATASET
import logging

logger = logging.getLogger(__name__)


def evaluate_answer(question: str, answer: str, ground_truth: str, reflection: dict) -> dict:
    answer_lower       = answer.lower()
    ground_truth_lower = ground_truth.lower()

    # Check key terms from ground truth appear in answer
    key_terms  = [w for w in ground_truth_lower.split() if len(w) > 4]
    matches    = [t for t in key_terms if t in answer_lower]
    precision  = len(matches) / len(key_terms) if key_terms else 0

    return {
        "question":        question,
        "answer":          answer,
        "ground_truth":    ground_truth,
        "is_grounded":     reflection.get("is_grounded", False),
        "confidence":      reflection.get("confidence", 0.0),
        "term_precision":  round(precision, 2),
    }


def run_evaluation():
    results = []

    for item in EVAL_DATASET:
        logger.info(f"Evaluating: {item['question']}")
        result = retrieve_and_answer(item["question"])

        eval_result = evaluate_answer(
            question=item["question"],
            answer=result["answer"],
            ground_truth=item["ground_truth"],
            reflection=result["reflection"]
        )
        results.append(eval_result)

    # Summary metrics
    grounded_count  = sum(1 for r in results if r["is_grounded"])
    avg_confidence  = sum(r["confidence"] for r in results) / len(results)
    avg_precision   = sum(r["term_precision"] for r in results) / len(results)

    print("\n===== EVALUATION RESULTS =====")
    for r in results:
        print(f"\nQ  : {r['question']}")
        print(f"A  : {r['answer']}")
        print(f"GT : {r['ground_truth']}")
        print(f"Grounded  : {r['is_grounded']} | Confidence: {r['confidence']} | Precision: {r['term_precision']}")

    print("\n===== SUMMARY =====")
    print(f"Grounded answers : {grounded_count}/{len(results)}")
    print(f"Avg confidence   : {round(avg_confidence, 2)}")
    print(f"Avg precision    : {round(avg_precision, 2)}")

    return results