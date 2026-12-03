"""Campus Helpdesk Agent: starter version.

respond({"question": "..."}) -> {"answer": str, "sources": [circular ids], "handover": bool}

This starter is deliberately weak. Known problems you can fix:
  - It always picks the single best word-overlap circular, even when nothing fits.
  - It answers with the first sentence of that circular, not the sentence
    that actually answers the question.
  - It only hands over when the word "complain" appears.
  - It does not understand paraphrases or Tanglish.
Measure first (python evals/run_evals.py), change one thing, measure again.
"""

import re
import sys
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACK.parent / "common"))  # in the OfEd repo
sys.path.insert(0, str(PACK / "common"))  # in a starter repo or zip

import mock_llm  # noqa: E402

CIRCULARS_DIR = PACK / "data" / "circulars"


def load_circulars() -> dict[str, str]:
    docs = {}
    for path in sorted(CIRCULARS_DIR.glob("C*.md")):
        docs[path.stem] = path.read_text(encoding="utf-8")
    return docs


CIRCULARS = load_circulars()


def body_of(text: str) -> str:
    """Drop the header lines; keep the last paragraph (the circular body)."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    return paragraphs[-1]


def respond(case_input: dict) -> dict:
    question = case_input.get("question", "")

    if re.search(r"\bcomplain", question, re.IGNORECASE):
        return {
            "answer": "I am passing this to the grievance cell. A staff member will contact you.",
            "sources": [],
            "handover": True,
        }

    (best_id, score), = mock_llm.retrieve(question, CIRCULARS, k=1)
    if score == 0:
        return {"answer": "I don't know. Please ask the college office.", "sources": [], "handover": False}

    answer = mock_llm.first_sentences(body_of(CIRCULARS[best_id]), n=1)
    return {"answer": answer, "sources": [best_id], "handover": False}
