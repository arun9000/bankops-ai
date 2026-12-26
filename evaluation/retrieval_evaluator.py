
import json
from pathlib import Path

from backend.app.ingestion.embeddings import generate_query_embedding
from backend.app.retrieval.search import search_similar_chunks


# ==========================================
# LOAD EVALUATION DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "test_questions.json", "r", encoding="utf-8") as file:
    test_cases = json.load(file)


# ==========================================
# EVALUATE RETRIEVAL
# ==========================================

def evaluate_retrieval():

    total_tests = len(test_cases)
    passed_tests = 0

    print("\n===================================")
    print(" BANKOPS AI - RETRIEVAL EVALUATION")
    print("===================================\n")

    for index, test in enumerate(test_cases, start=1):

        question = test["question"]
        expected_keywords = test["expected_keywords"]
        expected_page = test["expected_page"]

        print(f"\nTest {index}: {question}")

        # Generate query embedding
        query_vector = generate_query_embedding(question)

        # Retrieve top 3 chunks
        results = search_similar_chunks(query_vector, limit=3)

        # Combine retrieved content
        retrieved_text = " ".join(
            item["content"] for item in results
        ).lower()

        # Check expected keywords
        keyword_matches = [
            keyword
            for keyword in expected_keywords
            if keyword.lower() in retrieved_text
        ]

        keyword_pass = (
            len(keyword_matches) == len(expected_keywords)
        )

        # Check expected page
        if expected_page is None:
            page_pass = True
        else:
            page_pass = any(
                item["page"] == expected_page
                for item in results
            )

        # Missing-information test
        if not expected_keywords and expected_page is None:
            test_pass = len(results) == 0
        else:
            test_pass = keyword_pass and page_pass

        if test_pass:
            passed_tests += 1

        print("Retrieved chunks:", len(results))
        print("Matched keywords:", keyword_matches)
        print("Expected page:", expected_page)
        print("Result:", "PASS" if test_pass else "FAIL")

    # ======================================
    # FINAL REPORT
    # ======================================

    print("\n===================================")
    print(" EVALUATION SUMMARY")
    print("===================================")

    print(f"Total tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {total_tests - passed_tests}")

    score = (
        passed_tests / total_tests * 100
        if total_tests else 0
    )

    print(f"Evaluation score: {score:.2f}%")

    print("===================================\n")


if __name__ == "__main__":
    evaluate_retrieval()
