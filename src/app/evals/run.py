import argparse
import json
from datetime import datetime
from pathlib import Path
from statistics import mean
from time import perf_counter

from app.hybrid_retrieve import hybrid_retrieve_chunks
from app.rerank import hybrid_rerank_retrieve
from app.retrieve import retrieve_chunks

PROJECT_ROOT = Path(__file__).resolve().parents[3]

EVAL_FILE = PROJECT_ROOT / "evals" / "rag_eval_set.jsonl"

REPORT_DIR = PROJECT_ROOT / "evals"

VECTOR_REPORT_FILE = REPORT_DIR / "vector_retrieval_report.md"
HYBRID_REPORT_FILE = REPORT_DIR / "hybrid_retrieval_report.md"
RERANK_REPORT_FILE = REPORT_DIR / "reranked_retrieval_report.md"
COMPARISON_REPORT_FILE = REPORT_DIR / "improvement_comparison.md"

TOP_K = 5
CANDIDATE_K = 20


def normalize_text(text: str) -> str:
    """Normalize whitespace before comparing evidence."""
    return " ".join(text.split())


def markdown_escape(value) -> str:
    """Escape values for Markdown tables."""
    return str(value).replace("|", "\\|").replace("\n", " ").replace("\r", " ")


def load_evaluation_questions(file_path: Path) -> list[dict]:
    """Load and validate evaluation questions."""

    if not file_path.exists():
        raise FileNotFoundError(f"Evaluation file not found: {file_path}")

    questions = []

    required_fields = {
        "id",
        "question",
        "expected_answer",
        "source_file",
        "evidence",
        "answerable",
    }

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                question = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}") from exc

            missing = required_fields - question.keys()

            if missing:
                raise ValueError(f"Missing fields on line {line_number}: {missing}")

            if not isinstance(question["answerable"], bool):
                raise ValueError(f"'answerable' must be true or false on line {line_number}")

            questions.append(question)

    if not questions:
        raise ValueError("Evaluation dataset is empty.")

    question_ids = [question["id"] for question in questions]

    if len(question_ids) != len(set(question_ids)):
        raise ValueError("Duplicate question IDs found.")

    return questions


def is_relevant(chunk: dict, question: dict) -> bool:
    """
    A chunk is relevant when:
    1. Its source matches the expected source.
    2. Its text contains the expected evidence.
    """

    if chunk["source"] != question["source_file"]:
        return False

    chunk_text = normalize_text(chunk["text"])
    evidence = normalize_text(question["evidence"])

    return evidence in chunk_text


def get_retrieved_chunks(
    question: str,
    top_k: int,
    retrieval_method: str,
    candidate_k: int = CANDIDATE_K,
) -> list[dict]:
    """Run the selected retrieval approach."""

    if retrieval_method == "vector":
        return retrieve_chunks(
            question=question,
            top_k=top_k,
        )

    if retrieval_method == "hybrid":
        return hybrid_retrieve_chunks(
            question=question,
            top_k=top_k,
            candidate_k=candidate_k,
        )

    if retrieval_method == "reranked":
        return hybrid_rerank_retrieve(
            question=question,
            top_k=top_k,
            candidate_k=candidate_k,
        )

    raise ValueError(f"Unsupported retrieval method: {retrieval_method}")


def evaluate_retrieval(
    questions: list[dict],
    top_k: int = TOP_K,
    retrieval_method: str = "vector",
    candidate_k: int = CANDIDATE_K,
) -> dict:
    """Evaluate retrieval metrics and per-question performance."""

    answerable_questions = [question for question in questions if question["answerable"]]

    unanswerable_questions = [question for question in questions if not question["answerable"]]

    successful_retrievals = 0
    reciprocal_ranks = []

    question_results = []
    failures = []
    retrieval_latencies = []

    for index, question in enumerate(answerable_questions, start=1):
        print(
            f"\r[{retrieval_method.upper()}] Evaluating {index}/{len(answerable_questions)}",
            end="",
            flush=True,
        )

        start_time = perf_counter()

        retrieved_chunks = get_retrieved_chunks(
            question=question["question"],
            top_k=top_k,
            retrieval_method=retrieval_method,
            candidate_k=candidate_k,
        )

        elapsed_time = perf_counter() - start_time
        retrieval_latencies.append(elapsed_time)

        relevant_ranks = [
            rank
            for rank, chunk in enumerate(retrieved_chunks, start=1)
            if is_relevant(chunk, question)
        ]

        first_relevant_rank = relevant_ranks[0] if relevant_ranks else None

        if first_relevant_rank is not None:
            successful_retrievals += 1
            reciprocal_rank = 1 / first_relevant_rank
        else:
            reciprocal_rank = 0

        reciprocal_ranks.append(reciprocal_rank)

        result = {
            "id": question["id"],
            "question": question["question"],
            "expected_answer": question["expected_answer"],
            "expected_source": question["source_file"],
            "evidence": question["evidence"],
            "retrieved_chunks": retrieved_chunks,
            "first_relevant_rank": first_relevant_rank,
            "reciprocal_rank": reciprocal_rank,
            "success": first_relevant_rank is not None,
            "latency_seconds": elapsed_time,
        }

        question_results.append(result)

        if not result["success"]:
            failures.append(result)

    print()

    total_answerable = len(answerable_questions)

    recall_at_k = successful_retrievals / total_answerable if total_answerable else 0

    mrr = mean(reciprocal_ranks) if reciprocal_ranks else 0

    average_latency = mean(retrieval_latencies) if retrieval_latencies else 0

    return {
        "retrieval_method": retrieval_method,
        "total_questions": len(questions),
        "answerable_questions": answerable_questions,
        "unanswerable_questions": unanswerable_questions,
        "successful_retrievals": successful_retrievals,
        "failed_retrievals": len(failures),
        "recall_at_k": recall_at_k,
        "mrr": mrr,
        "average_latency": average_latency,
        "question_results": question_results,
        "failures": failures,
        "top_k": top_k,
        "candidate_k": candidate_k,
    }


def generate_markdown_report(results: dict) -> str:
    """Generate a detailed report for one retrieval method."""

    total = results["total_questions"]
    answerable = len(results["answerable_questions"])
    unanswerable = len(results["unanswerable_questions"])

    recall = results["recall_at_k"]
    mrr = results["mrr"]
    top_k = results["top_k"]
    method = results["retrieval_method"]

    lines = [
        "# RAG Retrieval Evaluation Report",
        "",
        f"**Retrieval method:** {method.title()}",
        "",
        f"**Generated:** {datetime.now().astimezone().isoformat(timespec='seconds')}",
        "",
        "## 1. Evaluation Overview",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Total questions | {total} |",
        f"| Answerable questions | {answerable} |",
        f"| Unanswerable questions | {unanswerable} |",
        f"| Top K | {top_k} |",
        f"| Candidate K | {results['candidate_k']} |",
        "",
        "## 2. Evaluation Methodology",
        "",
        "A retrieved chunk is considered relevant only when its source "
        "matches the expected source file and its text contains the "
        "expected evidence.",
        "",
        "Unanswerable questions are excluded from Recall@K and MRR.",
        "",
        "## 3. Evaluation Metrics",
        "",
        f"### Recall@{top_k}",
        "",
        f"{results['successful_retrievals']} / {answerable} = {recall:.4f} ({recall:.2%})",
        "",
        "### Mean Reciprocal Rank (MRR)",
        "",
        f"MRR = {mrr:.4f}",
        "",
        "### Average Retrieval Latency",
        "",
        f"{results['average_latency']:.4f} seconds per question.",
        "",
        "Latency is measured around the retrieval call. It can include "
        "model initialization or other first-call overhead.",
        "",
        "## 4. Overall Results",
        "",
        "| Metric | Result |",
        "|---|---:|",
        f"| Recall@{top_k} | {recall:.2%} |",
        f"| MRR | {mrr:.4f} |",
        f"| Successful retrievals | {results['successful_retrievals']}/{answerable} |",
        f"| Failed retrievals | {results['failed_retrievals']} |",
        f"| Average latency | {results['average_latency']:.4f} seconds |",
        "",
        "## 5. Per-Question Results",
        "",
    ]

    for result in results["question_results"]:
        lines.extend(
            [
                f"### {result['id']}",
                "",
                f"**Question:** {result['question']}",
                "",
                f"**Expected answer:** {result['expected_answer']}",
                "",
                f"**Expected source:** `{result['expected_source']}`",
                "",
                f"**Expected evidence:** {result['evidence']}",
                "",
            ]
        )

        if result["success"]:
            lines.append(f"**First relevant rank:** {result['first_relevant_rank']}")
            lines.append("")
            lines.append(f"**Reciprocal rank:** {result['reciprocal_rank']:.4f}")
        else:
            lines.append("**Retrieval result:** Failed")

        lines.extend(
            [
                "",
                f"**Retrieval latency:** {result['latency_seconds']:.4f} seconds",
                "",
                "| Rank | Chunk ID | Source | Score | Relevant |",
                "|---:|---|---|---:|---|",
            ]
        )

        for rank, chunk in enumerate(
            result["retrieved_chunks"],
            start=1,
        ):
            relevant = is_relevant(
                chunk,
                {
                    "source_file": result["expected_source"],
                    "evidence": result["evidence"],
                },
            )

            lines.append(
                f"| {rank} "
                f"| `{markdown_escape(chunk['id'])}` "
                f"| `{markdown_escape(chunk['source'])}` "
                f"| {chunk.get('score', 0):.4f} "
                f"| {'Yes' if relevant else 'No'} |"
            )

        if not result["retrieved_chunks"]:
            lines.append("| - | No chunks retrieved | - | - | No |")

        lines.append("")

    lines.extend(
        [
            "## 6. Retrieval Failure Analysis",
            "",
        ]
    )

    if results["failures"]:
        lines.append(
            f"{len(results['failures'])} answerable questions did not "
            f"retrieve a relevant chunk in the top {top_k}."
        )
        lines.append("")

        for failure in results["failures"]:
            lines.extend(
                [
                    f"### {failure['id']}",
                    "",
                    f"**Question:** {failure['question']}",
                    "",
                    f"**Expected source:** `{failure['expected_source']}`",
                    "",
                    "**Retrieved sources:**",
                    "",
                ]
            )

            for chunk in failure["retrieved_chunks"]:
                lines.append(
                    f"- `{chunk['source']}` ({chunk['id']}, score: {chunk.get('score', 0):.4f})"
                )

            lines.append("")
    else:
        lines.append("No retrieval failures were found.")
        lines.append("")

    lines.extend(
        [
            "## 7. Unanswerable Questions",
            "",
        ]
    )

    for question in results["unanswerable_questions"]:
        lines.append(f"- **{question['id']}:** {question['question']}")

    lines.extend(
        [
            "",
            "These questions are excluded from Recall@K and MRR. "
            "Answer-generation abstention is evaluated separately.",
            "",
            "## 8. Conclusion",
            "",
            f"{method.title()} achieved Recall@{top_k} of {recall:.2%} and MRR of {mrr:.4f}.",
            "",
        ]
    )

    return "\n".join(lines)


def get_comparison_status(
    vector_rank,
    hybrid_rank,
    reranked_rank,
):
    """Describe how the first relevant rank changes across methods."""

    if vector_rank is None and hybrid_rank is not None:
        hybrid_status = "Recovered"
    elif vector_rank is not None and hybrid_rank is None:
        hybrid_status = "Lost"
    elif vector_rank is None and hybrid_rank is None:
        hybrid_status = "Not found"
    elif hybrid_rank < vector_rank:
        hybrid_status = "Improved"
    elif hybrid_rank > vector_rank:
        hybrid_status = "Worsened"
    else:
        hybrid_status = "Unchanged"

    if hybrid_rank is None and reranked_rank is not None:
        rerank_status = "Recovered"
    elif hybrid_rank is not None and reranked_rank is None:
        rerank_status = "Lost"
    elif hybrid_rank is None and reranked_rank is None:
        rerank_status = "Not found"
    elif reranked_rank < hybrid_rank:
        rerank_status = "Improved"
    elif reranked_rank > hybrid_rank:
        rerank_status = "Worsened"
    else:
        rerank_status = "Unchanged"

    return hybrid_status, rerank_status


def generate_comparison_report(
    vector_results: dict,
    hybrid_results: dict,
    reranked_results: dict,
) -> str:
    """Generate the three-way before-and-after comparison."""


    vector_by_id = {result["id"]: result for result in vector_results["question_results"]}

    hybrid_by_id = {result["id"]: result for result in hybrid_results["question_results"]}

    reranked_by_id = {result["id"]: result for result in reranked_results["question_results"]}

    lines = [
        "# RAG Retrieval Improvement Comparison",
        "",
        f"**Generated:** {datetime.now().astimezone().isoformat(timespec='seconds')}",
        "",
        "## 1. Evaluation Configuration",
        "",
        f"- Total questions: {vector_results['total_questions']}",
        f"- Answerable questions: {len(vector_results['answerable_questions'])}",
        f"- Unanswerable questions: {len(vector_results['unanswerable_questions'])}",
        f"- Final top K: {vector_results['top_k']}",
        f"- Hybrid candidate K: {reranked_results['candidate_k']}",
        "- Same dataset and relevance criteria for all methods.",
        "",
        "## 2. Overall Before vs After Comparison",
        "",
        "| Metric | Vector Search | Hybrid Search | Hybrid + Reranking |",
        "|---|---:|---:|---:|",
        f"| Recall@{vector_results['top_k']} | "
        f"{vector_results['recall_at_k']:.2%} | "
        f"{hybrid_results['recall_at_k']:.2%} | "
        f"{reranked_results['recall_at_k']:.2%} |",
        f"| MRR | {vector_results['mrr']:.4f} | "
        f"{hybrid_results['mrr']:.4f} | "
        f"{reranked_results['mrr']:.4f} |",
        f"| Successful retrievals | "
        f"{vector_results['successful_retrievals']} | "
        f"{hybrid_results['successful_retrievals']} | "
        f"{reranked_results['successful_retrievals']} |",
        f"| Failed retrievals | "
        f"{vector_results['failed_retrievals']} | "
        f"{hybrid_results['failed_retrievals']} | "
        f"{reranked_results['failed_retrievals']} |",
        f"| Average latency (seconds) | "
        f"{vector_results['average_latency']:.4f} | "
        f"{hybrid_results['average_latency']:.4f} | "
        f"{reranked_results['average_latency']:.4f} |",
        "",
        "## 3. Improvement Over Previous Stage",
        "",
        "| Metric | Vector to Hybrid | Hybrid to Reranked |",
        "|---|---:|---:|",
        f"| Recall@{vector_results['top_k']} change | "
        f"{(hybrid_results['recall_at_k'] - vector_results['recall_at_k']) * 100:+.2f} "
        f"percentage points | "
        f"{(reranked_results['recall_at_k'] - hybrid_results['recall_at_k']) * 100:+.2f} "
        f"percentage points |",
        f"| MRR change | "
        f"{hybrid_results['mrr'] - vector_results['mrr']:+.4f} | "
        f"{reranked_results['mrr'] - hybrid_results['mrr']:+.4f} |",
        "",
        "## 4. Per-Question Comparison",
        "",
        "| Question | Vector rank | Hybrid rank | Reranked rank | "
        "Vector to Hybrid | Hybrid to Reranked |",
        "|---|---:|---:|---:|---|---|",
    ]

    for question_id, vector in vector_by_id.items():
        hybrid = hybrid_by_id[question_id]
        reranked = reranked_by_id[question_id]

        vector_rank = vector["first_relevant_rank"]
        hybrid_rank = hybrid["first_relevant_rank"]
        reranked_rank = reranked["first_relevant_rank"]

        hybrid_status, rerank_status = get_comparison_status(
            vector_rank,
            hybrid_rank,
            reranked_rank,
        )

        lines.append(
            f"| {question_id} | "
            f"{vector_rank if vector_rank is not None else '-'} | "
            f"{hybrid_rank if hybrid_rank is not None else '-'} | "
            f"{reranked_rank if reranked_rank is not None else '-'} | "
            f"{hybrid_status} | {rerank_status} |"
        )

    lines.extend(
        [
            "",
            "## 5. Conclusion",
            "",
            "This evaluation compares the original Vector Search, "
            "Hybrid Search, and Hybrid Search with Cross-Encoder Reranking "
            "using the same evaluation dataset.",
            "",
            "Hybrid Search is measured against the Vector Search baseline. "
            "Reranking is measured against Hybrid Search to isolate the "
            "effect of the second improvement.",
            "",
            "Review the per-question results and verify evaluation evidence "
            "before treating these measurements as final.",
            "",
        ]
    )

    return "\n".join(lines)


def save_report(report: str, file_path: Path) -> None:
    """Save a Markdown report."""

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    file_path.write_text(
        report,
        encoding="utf-8",
    )

    print(f"Detailed report saved to: {file_path}")


def print_metrics(results: dict) -> None:
    """Print evaluation metrics."""

    answerable = len(results["answerable_questions"])

    print(f"\n========== {results['retrieval_method'].upper()} RESULTS ==========")

    print(f"Total questions: {results['total_questions']}")
    print(f"Answerable questions: {answerable}")
    print(f"Unanswerable questions: {len(results['unanswerable_questions'])}")
    print(f"Top K: {results['top_k']}")

    if results["retrieval_method"] == "reranked":
        print(f"Candidate K: {results['candidate_k']}")

    print("\n========== METRICS ==========")

    print(f"Recall@{results['top_k']}: {results['recall_at_k']:.4f} ({results['recall_at_k']:.2%})")

    print(f"MRR: {results['mrr']:.4f}")

    print(f"Successful retrievals: {results['successful_retrievals']}/{answerable}")

    print(f"Failed retrievals: {results['failed_retrievals']}")

    print(f"Average latency: {results['average_latency']:.4f} seconds")


def main():
    parser = argparse.ArgumentParser(description="Compare Vector, Hybrid and Reranked retrieval.")

    parser.add_argument(
        "--top-k",
        type=int,
        default=TOP_K,
        help="Number of final chunks to return.",
    )

    parser.add_argument(
        "--candidate-k",
        type=int,
        default=CANDIDATE_K,
        help="Number of Hybrid Search candidates for reranking.",
    )

    args = parser.parse_args()

    if args.top_k < 1:
        parser.error("--top-k must be at least 1")

    if args.candidate_k < args.top_k:
        parser.error("--candidate-k must be greater than or equal to --top-k")

    questions = load_evaluation_questions(EVAL_FILE)

    print(f"Loaded {len(questions)} evaluation questions.")

    # 1. Original Vector Search.
    vector_results = evaluate_retrieval(
        questions=questions,
        top_k=args.top_k,
        retrieval_method="vector",
        candidate_k=args.candidate_k,
    )

    print_metrics(vector_results)

    save_report(
        generate_markdown_report(vector_results),
        VECTOR_REPORT_FILE,
    )

    # 2. Hybrid Search.
    hybrid_results = evaluate_retrieval(
        questions=questions,
        top_k=args.top_k,
        retrieval_method="hybrid",
        candidate_k=args.candidate_k,
    )

    print_metrics(hybrid_results)

    save_report(
        generate_markdown_report(hybrid_results),
        HYBRID_REPORT_FILE,
    )

    # 3. Hybrid Search + Cross-Encoder Reranking.
    reranked_results = evaluate_retrieval(
        questions=questions,
        top_k=args.top_k,
        retrieval_method="reranked",
        candidate_k=args.candidate_k,
    )

    print_metrics(reranked_results)

    save_report(
        generate_markdown_report(reranked_results),
        RERANK_REPORT_FILE,
    )

    # 4. Generate the three-way comparison.
    comparison_report = generate_comparison_report(
        vector_results=vector_results,
        hybrid_results=hybrid_results,
        reranked_results=reranked_results,
    )

    save_report(
        comparison_report,
        COMPARISON_REPORT_FILE,
    )

    print("\n========== FINAL COMPARISON ==========")

    print(f"Vector Recall@{args.top_k}: {vector_results['recall_at_k']:.2%}")

    print(f"Hybrid Recall@{args.top_k}: {hybrid_results['recall_at_k']:.2%}")

    print(f"Hybrid + Reranking Recall@{args.top_k}: {reranked_results['recall_at_k']:.2%}")

    print(f"\nVector MRR: {vector_results['mrr']:.4f}")
    print(f"Hybrid MRR: {hybrid_results['mrr']:.4f}")
    print(f"Hybrid + Reranking MRR: {reranked_results['mrr']:.4f}")

    print("\nAll evaluation reports generated successfully.")


if __name__ == "__main__":
    main()
