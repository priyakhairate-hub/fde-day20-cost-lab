"""Given. Offline stand-in for the course LLM client, so the lab runs with no API key.

count_tokens(text, model)  approximates each model's tokenizer.
ask(model, question, temperature)  returns a recorded answer and the seconds it took.
"""
import math
import random

_TOKENIZER = {"large-model": 4.0, "small-model": 3.5}   # characters per token

_ANSWERS = {
    "large-model": ("Yes. You can return an unopened phone within 7 days of delivery for a full refund. "
                    "An opened phone can be returned only if it is faulty; we will inspect it first.", 2.1),
    "small-model": ("Yes, within 7 days of delivery if it is unopened. Opened phones only if faulty.", 0.6),
}


def count_tokens(text, model):
    """Number of tokens `model` reads for `text`."""
    if model not in _TOKENIZER:
        raise KeyError(f"unknown model {model!r}")
    return math.ceil(len(text) / _TOKENIZER[model])


def ask(model, question, temperature=1.0):
    """Ask `model` the question. Returns (answer, seconds)."""
    if model not in _ANSWERS:
        raise KeyError(f"unknown model {model!r}")
    answer, seconds = _ANSWERS[model]
    if temperature > 0:   # above 0 the wording changes from run to run
        answer += random.choice(["", " Thanks for asking!", " Hope that helps."])
    return answer, seconds
