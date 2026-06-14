from __future__ import annotations

from agents.classifier_agent import classify_message
from evaluation.test_cases import TEST_CASES


def run_classification_evaluation():
    correct = 0
    results = []

    for case in TEST_CASES:
        predicted = classify_message(case["input"])
        expected = case["expected_class"]
        is_correct = predicted == expected
        if is_correct:
            correct += 1
        results.append(
            {
                "input": case["input"],
                "expected": expected,
                "predicted": predicted,
                "correct": is_correct,
            }
        )

    accuracy = correct / len(TEST_CASES) if TEST_CASES else 0.0
    return accuracy, results
