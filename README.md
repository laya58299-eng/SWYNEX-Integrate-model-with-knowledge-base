# SWYNEX — Integrate Model with Knowledge Base (Task 02)

A simulated support knowledge assistant that retrieves relevant reference records from structured knowledge files and constrains answers strictly to retrieved evidence.

## Original-to-Output Workflow

1. **Input Ingestion:** `src/assistant.py` loads structured reference records from `data/data-dictionary (2).csv` and test queries from `data/mock-input (1).json` (or `mock-input.json`).
2. **Keyword Retrieval:** Each query is tokenized into lowercase keywords (length > 2) and scored against all fields in every reference record.
3. **Evidence Grounding & Constraint:**
   - If one or more records match (`score > 0`), the assistant ranks the top matches (up to 3) and generates an answer grounded strictly in the top matching record.
   - If no reference record matches, the assistant refuses to speculate and returns `"Insufficient evidence in reference records to answer reliably."` (`"grounded": false`).
4. **Structured Output:** Results are returned as JSON containing `query`, `answer`, `grounded` status, and supporting `evidence` (`row_index`, `score`, and `record`).

## Repository Structure

* `src/assistant.py` — Working Python retrieval and evidence-constrained assistant script
* `data/data-dictionary (2).csv` — Reference schema and field definitions
* `data/mock-input (1).json` — Sample synthetic test queries
* `data/validation-template (1).csv` — Validation tracking template
* `data/SWYNEX_Task1_Intent_Matrix_and_Validation.xlsx` — Intent matrix and validation workbook
* `data/task-brief (1).pdf` & `data/learning-guide.pdf` — Task brief and reference guide

## Reproducibility: Setup, Inputs, Assumptions & Limitations

### Setup & How to Run
* **Requirements:** Python 3.10+ (uses only built-in `csv`, `json`, and `pathlib` libraries; no external dependencies required).
* **Command:**
  ```bash
  python src/assistant.py
