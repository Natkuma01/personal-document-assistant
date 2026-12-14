"""Milestone 3: Answers. Pipeline step 6: generate.

This file turns a question and the chunks that were found into an answer.

`generate_answer` is called for every question, by answer_question in
assistant.py. It builds the prompt, calls the model and reads the reply.

The starter pastes the chunks above the question and passes on whatever the
model says. In this milestone you make the assistant answer only from the
passages, list its sources, and say when your documents don't cover a
question.
"""

from helpers import models
from helpers.shapes import Answer, Chunk

# The instructions the model gets with every question. Yours go here.
SYSTEM_PROMPT = """You are a helpful AI assistant."""


def generate_answer(question: str, chunks: list[Chunk]) -> Answer:
    """Write an answer to the question from the chunks that were found.

    Once read_reply checks the model's reply, this is where a reply that
    fails a check is dealt with: ask the model once more, showing it its
    first reply and what was wrong with it. A reply that can't be checked
    should not be shown as an answer.

    Starter version: calls the model once and uses whatever comes back.
    """
    messages = build_prompt(question, chunks)
    reply = models.chat(messages)
    return read_reply(reply, chunks)


def build_prompt(question: str, chunks: list[Chunk]) -> list[dict]:
    """Build the messages sent to the model: the instructions, the passages, then the question.

    SYSTEM_PROMPT holds the instructions. The passages are the chunks the
    search found, and each one needs a label saying which file and page it
    came from, so that the model can name the sources it used.

    To see the exact text the model receives, open "What the model was
    given" under any answer in the app.

    Starter version: pastes the passages above the question, under
    instructions that say nothing about the documents. The model is free to
    ignore the passages, add to them from its own memory, or guess.
    """
    passages = "\n\n".join(chunk.text for chunk in chunks)
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"{passages}\n\n{question}"},
    ]


def read_reply(reply: str, chunks: list[Chunk]) -> Answer:
    """Turn the model's reply into an Answer, after checking it.

    An Answer has the text to show, the sources it came from, and `covered`:
    False when the documents don't have the answer. One source names a file
    and a page: see Source in helpers/shapes.py.

    When the reply fails a check, raise an error that says what is wrong,
    for example: raise ValueError("The reply is not a JSON object.")
    Don't return an Answer from a reply that failed a check. The error is
    how generate_answer knows to ask the model again.

    Starter version: uses the reply as it is. It lists no sources, always
    says the question was covered, and never raises an error.
    """
    return Answer(text=reply.strip(), sources=[], covered=True)
