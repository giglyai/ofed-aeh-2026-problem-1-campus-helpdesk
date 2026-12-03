# Problem 1: Campus Helpdesk Agent

OfEd Agent Engineering Hackathon 2026: Data, Evals & Optimisation. Starter pack.

Make your own copy with **Use this template** (top right), keep it public, and run the evals from the repo's top folder. Hackathon page: https://ofed.app/hackathon

## The problem

Students ask the same questions every day: fee dates, exam dates, hostel rules.
The answers are in college circulars, but nobody reads them. Build an agent that
answers from the circulars, cites the circular it used, says "I don't know" when
the circulars do not cover the question, and hands grievances to a human.

## What's in the pack

- `data/circulars/C01.md` to `C15.md`: 15 short circulars for Kaveri Arts & Science College, a fictional college.
- `agent/agent.py`: the starter agent. `respond({"question": ...})` returns `answer`, `sources` (circular ids) and `handover` (true or false).
- `evals/cases.jsonl`: 20 cases. Answerable questions with a citation, questions the circulars do not cover, and grievances that must go to a human.
- `evals/run_evals.py`: runs the evals.

## How to run

You need Python 3.10 or newer. No packages, no API key, no internet.

```
python evals/run_evals.py
```

Use `python3` if `python` is not found.

It prints one line per case, then `SCORE: <passed>/<total> = <pct>%`.
Details for every case are saved in `evals/last_run.json`.
The starter agent scores **6/20 = 30.0%**. That is your baseline.

The agent uses `common/mock_llm.py`, an offline mock model. To try a real
model, read the `call_llm` adapter at the bottom of that file. It is off unless
you set the environment variables. Real calls may cost money.

## What to change

Start in `agent/agent.py`. The docstring at the top lists its known weaknesses.

- Find the sentence that answers the question, not just the right circular.
- Say "I don't know" when no circular really fits. Do not guess.
- Spot grievances (staff behaviour, ragging, bribery) and set `handover` to true. Do not promise any outcome.
- Handle paraphrases and Tanglish ("exam eppo start aagum?").

## The rule

**If you can't measure it, you didn't improve it.**

- Run the evals before you change anything. Write down the baseline.
- Change one thing at a time. Run the evals again.
- You may add cases. Do not delete or weaken the 20 starter cases.
- The agent must not read label fields (expected verdicts, mistakes, categories) at run time. That is cheating, not improving.
- If you add a check type, add it to `common/ofed_eval.py` and explain it there.

## How to report

Put this at the top of your project README:

```
Baseline: 6/20 = 30.0%  (starter agent)
Improved: <passed>/<total> = <pct>%  (your agent, same 20 cases)
Extra cases: <n> added, <passed>/<n> pass
What changed: <three short lines>
What still fails: <case ids and why>
```

Attach your final `evals/last_run.json`.

## Data note

All data here is synthetic or public. Sources are listed.
- The circulars and the college are invented. Any match with a real college is by chance.
