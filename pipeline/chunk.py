"""Milestone 1: Documents. Pipeline step 2: chunk.

This file cuts the pages of your documents into chunks: pieces small
enough to search and to give to the model.

`python build_index.py` calls chunk_pages once, with all the pages, after
they have been cleaned in pipeline/parse.py.

chunk_pages starts as a simple placeholder. Replace its body and keep its
name, what it takes in and what it returns, so the rest of the project
keeps working. After each change, run `python build_index.py` and then
`python run_eval.py --label "what you changed"`.
"""

from pathlib import Path

from helpers import config
from helpers.shapes import Chunk, Page


import re

def chunk_pages(pages: list[Page]) -> list[Chunk]:
    """Cut the pages into chunks.

    Each chunk records the file and the pages it came from, so an answer can
    say where it was found. A chunk that begins on one page and ends on the
    next has a first_page and a last_page that differ.

    Every chunk needs an id of its own.

    What to build:

    - Cut at the end of a paragraph or a sentence, never in the middle of
      one. A blank line marks the end of a paragraph.
    - chunk_size in settings.toml is the number of characters to aim for,
      not a hard limit. A chunk can be a little longer so that a paragraph
      stays whole.
    - Keep a table in one chunk, even when it continues on the next page.
      That chunk's last_page is then the later page. A table here means
      lines that start with |, which is how a table is written in Markdown.
      Pages read with read_page_with_model in pipeline/parse.py have them.
      Plain text extraction does not mark where a table is.

    Starter version: cuts each page every chunk_size characters, at that
    exact character, even in the middle of a word. It cuts through the
    middle of sentences and tables.
    """
    size = config.settings.chunk_size

    blocks = []
    for page in pages:
        curr = []
        in_table = False

        for line in page.text.splitlines():
            is_table = line.strip().startswith("|")
            if not line.strip() or is_table != in_table:
                if curr:
                    blocks.append((page.source, page.page, "\n".join(curr)))
                curr = []
            in_table = is_table
            if line.strip():
                curr.append(line)

        # the page ended, so save what's left in curr
        if curr:
            blocks.append((page.source, page.page, "\n".join(curr)))

    parts = []
    for source, num, text in blocks:
        if text.startswith("|") or len(text) <= size:
            parts.append((source, num, text))
            continue

        piece = ""

        for sentence in re.split(r"(?<=[.!?])\s+", text):
            if piece and len(piece) + len(sentence) > size:
                parts.append((source, num, piece))
                piece = ""
            piece = (piece + " " + sentence).strip()

        # the block ended, so save what's left in piece
        if piece:
            parts.append((source, num, piece))

    # print("blocks: ", len(blocks), "longest: ", max(len(text) for source, num, text in blocks))
    # print("parts: ", len(parts), "longest: ", max(len(text) for source, num, text in parts))


    chunks = []

    for source, num, text in parts:
        is_table = text.startswith("|")
        joined = False

        if chunks and chunks[-1].source == source:
            last = chunks[-1]
            last_is_table = last.text.startswith("|")

            if is_table and last_is_table:
                last.text = last.text + "\n" + text
                joined = True
            elif not is_table and not last_is_table and len(last.text) + len(text) <= size:
                last.text = last.text + "\n\n" + text
                joined = True

            if joined:
                last.last_page = num

        if not joined:
            name = Path(source).stem
            chunks.append(Chunk(
                id=f"{name}-p{num}-c{len(chunks)}",
                source=source,
                first_page=num,
                last_page=num,
                text=text,
            ))

    return chunks
