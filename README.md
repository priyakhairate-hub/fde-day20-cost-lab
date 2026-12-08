# Day 20 lab · Brightmart: what will the support bot cost?

**FDE 120-Day · L1 GenAI Developer · Week 4 · Day 20 · LLM fundamentals: tokens, context, sampling, models and cost**

Brightmart wants a chat assistant on its website for return, refund and warranty questions.
Before they choose a model, their support head asks you two things:

1. What will one chat cost, and what will 10,000 chats a month cost?
2. Is the cheaper model good enough for these questions?

Most of the code is written for you. You complete the logic in **3 gaps** in `cost_lab.py` (about 4 lines),
run it, and write your recommendation in `FINDINGS.md`.

## Requirements

| # | Requirement | Where |
|---|---|---|
| R1 | `chat_cost()` counts the prompt tokens and the answer tokens **with the model's own tokenizer** and prices them (prompt at `in`, answer at `out`, prices per 1 million tokens). | Gap 1 |
| R2 | `monthly_cost()` returns the cost of one chat times `chats`. | Gap 2 |
| R3 | `compare()` adds one row per model: `(model, answer, seconds, cost of this chat)`. | Gap 3 |
| R4 | `FINDINGS.md`: which model you recommend for Brightmart and why, with the monthly cost of each. | FINDINGS.md |

`llm.py` is given. It works offline (no API key): `count_tokens(text, model)` and `ask(model, question, temperature)`.

## Run it on your laptop

```bash
python -m pip install pytest
python -m pytest tests/        # 4 public tests
python cost_lab.py             # prints the comparison
```

## Submit

```bash
git add .
git commit -m "Complete chat cost, monthly cost and model comparison"
git push
```

Every push to `main` is evaluated by NxtReady within about a minute. Your score appears in NxtReady and on the commit's **NxtReady Eval** check.

| Part | Points |
|---|---|
| Public tests: the 4 tests in `tests/` | 40 |
| Hidden tests: 5 edge cases run only by the evaluator | 40 |
| Quality: lint clean, clear commit message, FINDINGS.md written | 20 |
| **Pass mark** | **70** |

Push as many times as you like. Your best score counts.
