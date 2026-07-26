"""Runs EVAL_CASES against the real search_knowledge_base tool - real
Postgres, real Ollama embeddings. Not part of the pytest/CI suite (those
are mocked and fast); this is a manual, periodic check against live
services, producing a results report checked into the repo.

Usage: python3 -m evals.run_evals
"""

import datetime

from evals.dataset import EVAL_CASES
from server import search_knowledge_base

TOP_K = 3


def run():
    rows = []
    top1_hits = 0
    topk_hits = 0

    for case in EVAL_CASES:
        results = search_knowledge_base(query=case["query"], limit=TOP_K)
        sources = [r["source"] for r in results]

        top1 = sources[0] if sources else None
        is_top1_hit = top1 == case["expected_source"]
        is_topk_hit = case["expected_source"] in sources

        top1_hits += is_top1_hit
        topk_hits += is_topk_hit

        rows.append(
            {
                "query": case["query"],
                "expected": case["expected_source"],
                "got_top1": top1,
                "top1_hit": is_top1_hit,
                "topk_hit": is_topk_hit,
            }
        )

    write_report(rows, top1_hits, topk_hits)


def write_report(rows, top1_hits, topk_hits):
    total = len(rows)
    lines = [
        "# Eval Results",
        "",
        f"Run: {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}",
        "",
        f"Top-1 accuracy: {top1_hits}/{total}",
        f"Top-{TOP_K} recall: {topk_hits}/{total}",
        "",
        "| Query | Expected | Got (top-1) | Top-1 | Top-3 |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['query']} | {row['expected']} | {row['got_top1']} | "
            f"{'✅' if row['top1_hit'] else '❌'} | {'✅' if row['topk_hit'] else '❌'} |"
        )

    report = "\n".join(lines) + "\n"
    with open("evals/RESULTS.md", "w") as f:
        f.write(report)

    print(report)


if __name__ == "__main__":
    run()
