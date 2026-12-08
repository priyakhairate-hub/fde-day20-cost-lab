"""Day 20 lab: complete the logic in the 3 marked gaps (about 4 lines).
Everything else is written for you. count_tokens() and ask() come from llm.py."""
from llm import count_tokens, ask

PRICES = {   # rupees per 1 million tokens (sample prices)
    "large-model": {"in": 250, "out": 1000},
    "small-model": {"in": 15, "out": 60},
}

QUESTION = "Can I return my phone after opening the box? I bought it 5 days ago."


def chat_cost(model, prompt, answer):
    # GAP 1 (2 lines): count the prompt tokens and the answer tokens
    tin = ...
    tout = ...
    p = PRICES[model]
    return (tin * p["in"] + tout * p["out"]) / 1_000_000


def monthly_cost(model, prompt, answer, chats=10_000):
    # GAP 2 (1 line): cost of one chat x chats in a month
    return ...


def compare(question):
    rows = []
    for model in PRICES:
        answer, seconds = ask(model, question, temperature=0)
        # GAP 3 (1 line): add (model, answer, seconds, cost of this chat) to rows
        ...
    return rows


if __name__ == "__main__":
    for model, answer, seconds, cost in compare(QUESTION):
        month = monthly_cost(model, QUESTION, answer)
        print(f"{model:12} {seconds:4.1f} s   ₹{cost:.4f} a chat   ₹{month:,.0f} a month")
        print(f"   {answer}\n")
