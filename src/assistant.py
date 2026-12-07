import csv
import json
from pathlib import Path


def load_csv_records(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(mode="r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_mock_inputs(paths: list[Path]) -> list[dict]:
    for path in paths:
        if path.exists():
            with path.open(mode="r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                return data.get("cases", data.get("inputs", [data]))
    return []


def retrieve_evidence(query: str, records: list[dict]) -> list[dict]:
    terms = [w.strip(".,!?").lower() for w in query.split() if len(w.strip(".,!?")) > 2]
    matches = []
    for idx, row in enumerate(records, start=1):
        blob = " ".join(str(v) for v in row.values() if v is not None).lower()
        score = sum(1 for t in terms if t in blob)
        if score > 0:
            matches.append((score, idx, row))
    matches.sort(key=lambda item: item[0], reverse=True)
    return [{"row_index": idx, "score": score, "record": row} for score, idx, row in matches[:3]]


def answer_query(query: str, records: list[dict]) -> dict:
    evidence = retrieve_evidence(query, records)
    if not evidence:
        return {
            "query": query,
            "answer": "Insufficient evidence in reference records to answer reliably.",
            "grounded": False,
            "evidence": [],
        }
    top_record = evidence[0]["record"]
    summary = " | ".join(f"{k}: {v}" for k, v in top_record.items() if v)
    return {
        "query": query,
        "answer": f"Grounded reference match: {summary}",
        "grounded": True,
        "evidence": evidence,
    }


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent if Path(__file__).parent.name == "src" else Path(__file__).resolve().parent
    records = load_csv_records(repo_root / "data" / "data-dictionary (2).csv")
    mock_inputs = load_mock_inputs([
        repo_root / "data" / "mock-input (1).json",
        repo_root / "data" / "mock-input.json",
        repo_root / "mock-input.json",
    ])

    for item in mock_inputs[:5]:
        query = item.get("query") or item.get("prompt") or item.get("question") or str(item)
        result = answer_query(query, records)
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
