# Write-up

Fill in each section in your own words. Keep the whole write-up to about one page. Replace the text in *italics*.

## My documents and who the assistant is for

I have 10 documents about me: a PDF timeline with my dates, jobs and certificates, and nine Markdown files about my internship, teaching, projects, restaurant career, studies and how I use AI. The assistant is for recruiters who visit my portfolio and want to ask about my background.

## Why my chunks are this size

I kept chunk_size at 500 characters because most of my chunks then stay on one topic, so a fact is easier to find, but they are still long enough to make sense on their own.

## How it scores

*The scores from your best version, from results.csv. Say in a sentence what each score means for someone using the assistant.*

## Which version is better, and why

I compared "search by meaning" with "hybrid search", which adds keyword search. Search by meaning is better: recall was 1.00 and hybrid got 0.90, precision was 0.70 and hybrid got 0.60, and phrase_match was 1.00 and hybrid got 0.90. For my question about Koyo, hybrid pushed the right passage out of the top 4. I think common words like "Natalie" and "work" gave extra points to passages that didn't have the answer. My test has only 10 questions with answers, so one question changes recall and phrase_match by 0.10.

## Where it still fails

*Two or three questions it still gets wrong. For each one, say whether the search missed the right passage or the answer went wrong.*

## What I would try next

*One or two changes you would make with more time, and what you expect each one to fix.*
