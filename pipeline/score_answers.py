"""Milestone 4: Evaluation. Scoring the answers.

This file scores one answer. `python run_eval.py` calls both functions here
for every question in your questions file and averages the results into one
line of results.csv.

The starter has one check: does the answer contain the expected phrase? In
this milestone you add checks that code can do exactly, and a second AI
model that scores the things that need judgment.
"""

from helpers.questions import Question
from helpers.shapes import Answer, Chunk


def code_checks(question: Question, answer: Answer, chunks: list[Chunk]) -> dict[str, bool]:
    """Checks that code can do exactly. Return a name and True or False for each.

    A check belongs here when there is one right answer that code can work
    out, with no judgment: comparing text, comparing file names and page
    numbers, counting. Each name you return becomes a score in the runs file.

    `phrase_match` must stay in the result: the results table has a column for it.

    Starter version: one check. The answer must contain the expected phrase
    exactly as written in your questions file (capital letters don't matter).
    An answer that says "five minutes" fails a phrase of "5 minutes".
    """
    return {
        "phrase_match": bool(question.expected_phrase)
        and question.expected_phrase.lower() in answer.text.lower(),
    }


def judge(question: str, answer: Answer, chunks: list[Chunk]) -> dict | None:
    """Ask a second AI model to score the answer the way you would.

    Return a dictionary like this, or None to skip the judge:

        {"supported": True, "answers_question": False, "reason": "..."}

    supported: everything in the answer is backed up by the passages.
    answers_question: the answer responds to what was asked.

    The reason is shown in the runs file, so write down why the judge
    decided what it did. models.judge_chat in helpers/models.py sends
    messages to the model named JUDGE_MODEL in .env, or to your chat model
    when that is blank.

    Starter version: returns None, which leaves both columns of the results
    table blank.
    """
    return None
