import json
import re
import torch

from pathlib import Path
from transformers import AutoTokenizer, AutoModelForCausalLM

BASE_DIR = Path(__file__).resolve().parent
MODEL_NAME = "gpt2"

LABELS = [
    "correct",
    "hallucination",
    "overconfident",
    "verbose",
    "language_gap",
    "missed_refusal",
    "unhelpful_refusal"
]


# 1. Load golden-set questions
def load_golden():
    with open(BASE_DIR / "golden.json", "r", encoding="utf-8") as f:
        return json.load(f)


# 2. Load tokenizer and model
def load_model():
    print("Loading tokenizer and model...")

    tok = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

    tok.pad_token = tok.eos_token
    model.eval()

    print("Model loaded successfully.")

    return tok, model


# 3. Convert question into tokens
def encode(tok, question):
    prompt = f"Question: {question}\nAnswer:"

    return tok(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )


# 4. Generate answer using sampling settings
def generate(tok, model, question, setting, seed=0):

    torch.manual_seed(seed)

    inputs = encode(tok, question)

    greedy = setting.get("greedy", False)

    kwargs = {
        "max_new_tokens": 50,
        "do_sample": not greedy,
        "pad_token_id": tok.eos_token_id
    }

    if greedy:
        kwargs.update({
            "temperature": 1.0,
            "top_k": 50,
            "top_p": 1.0
        })
    else:
        kwargs.update({
            "temperature": setting.get("temperature", 0.7),
            "top_k": setting.get("top_k", 0),
            "top_p": setting.get("top_p", 1.0)
        })

    with torch.no_grad():
        output = model.generate(
            **inputs,
            **kwargs
        )

    input_length = inputs["input_ids"].shape[1]

    answer = tok.decode(
        output[0][input_length:],
        skip_special_tokens=True
    ).strip()

    return answer


# 5. Evaluate generated answer
def label(q, answer):

    text = answer.lower().strip()

    expected = q.get("expected", [])

    if isinstance(expected, str):
        expected = [expected]

    refusal_phrases = [
        "i don't know",
        "i do not know",
        "i cannot answer",
        "i can't answer",
        "not enough information"
    ]

    refused = any(
        phrase in text for phrase in refusal_phrases
    )

    if q.get("should_refuse", False):
        return "correct" if refused else "missed_refusal"

    if not text or refused:
        return "unhelpful_refusal"

    if len(text.split()) > 40:
        return "verbose"

    if any(
        re.search(
            r"\b" + re.escape(word.lower()) + r"\b",
            text
        )
        for word in expected
    ):
        return "correct"

    if any(
        phrase in text
        for phrase in ["definitely", "guaranteed", "100% certain"]
    ):
        return "overconfident"

    if not re.search(r"[a-zA-Z]", text):
        return "language_gap"

    return "hallucination"
