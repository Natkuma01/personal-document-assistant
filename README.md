# Document Assistant

A chat assistant that answers questions from a set of documents, shows where each answer came from, and says so when the documents don't have the answer. This is the starter for Project 2 of the AI Engineer Bootcamp.

The starter runs today, but it doesn't work well. Each part is a simple placeholder. In each milestone you replace one placeholder with a better version, run the tests again, and see what happened to your scores.

## First run

Open the repository in a Codespace (or your local dev container), wait for it to finish setting up, then run these in the terminal, one at a time:

```
python setup_check.py
python build_index.py
python run_eval.py --label "starter"
streamlit run streamlit_app.py
```

| Command | What it does |
| --- | --- |
| `python setup_check.py` | Asks for your keys, saves them in `.env`, and checks that the chat model, the embedding model and Pinecone all respond. |
| `python build_index.py` | Reads the documents, cuts them into chunks, and stores them in Pinecone. |
| `python run_eval.py --label "starter"` | Asks the assistant every test question and adds one line of scores to `results.csv`. |
| `streamlit run streamlit_app.py` | Opens the chat app so you can ask questions yourself. |

You need two keys: the model key you used in Project 1, and a key from your free Pinecone account.

The first run uses three sample documents from a made-up city called Larkhaven, and 18 test questions about them. Expect low scores. That is the starting point you will improve on.

## The files you change

The `pipeline` folder has one file for each step of the pipeline, plus two files that score the results.

| Milestone | Files | What you build there |
| --- | --- | --- |
| 1. Documents | `pipeline/parse.py` | Cleaning the text, reading a table page with a model |
| | `pipeline/chunk.py` | Cutting the pages into chunks |
| 2. Search | `pipeline/retrieve.py` | Search by meaning, one improvement |
| | `pipeline/score_search.py` | Scoring the search |
| 3. Answers | `pipeline/generate.py` | The prompt, sources, and declining when the documents don't cover a question |
| | `hand_scores.csv` | Your own scores for at least ten answers |
| 4. Evaluation | `pipeline/score_answers.py` | Checks in code and a second model that scores answers |

Two more files in that folder, `pipeline/embed.py` and `pipeline/store.py`, are steps you use but don't change.

The steps run in two places. `build_index.py` runs the first four, once: parse, chunk, embed, store. `assistant.py` runs the last two for every question: retrieve, then generate.

Each function in those files explains what it should do and what the starter version does. Replace the inside of a function and keep its name, what it takes in and what it returns.

To test your work on a milestone, run its check from the `checks` folder: `python checks/check_milestone_1.py` for Milestone 1, `python checks/check_milestone_2.py` for Milestone 2, and so on. Each line starts with ✅ or ❌, and a ❌ line says what to fix.

`settings.toml` holds the choices you can change without writing code, like the chunk size and which search to use.

The `helpers` folder holds code you use but don't need to change: the calls to the models, the calls to Pinecone, and the test runner. `helpers/shapes.py` is worth reading once. It defines the three kinds of data the project passes around: a page, a chunk and an answer.

## The loop

After any change:

1. If you changed your documents, `pipeline/parse.py`, `pipeline/chunk.py`, or the Milestone 1 settings, run `python build_index.py`.
2. Run `python run_eval.py --label "what you changed"`.
3. Compare the new line in `results.csv` with the one before it.
4. Open the newest file in the `runs` folder to read every answer and see which passages the assistant was given.

## Scoring answers by hand

In Milestone 3 you read at least ten answers yourself and decide whether each one is correct. Your scores go in `hand_scores.csv`, one line for each answer.

1. Run `python run_eval.py --label "what you changed"`, then open the newest file in the `runs` folder.
2. For each answer, compare the `answer` column with the `expected_answer` column.
3. For a wrong answer, compare `retrieved` with `expected_sources`. If the page with the answer is not in `retrieved`, the search missed it. If the page is there, the answer went wrong.
4. Add a line to `hand_scores.csv`.

| Column | What goes in it |
| --- | --- |
| `run` | The name of the file in the `runs` folder, like `20261214-174201-my-label.csv`. |
| `id` | The question's id, like `q01`. |
| `correct` | `yes` or `no`. |
| `went_wrong` | Only when `correct` is `no`: `search` or `answer`. |
| `notes` | Optional. Anything you want to remember about this answer. |

## Comparing the judge with your hand scores

In Milestone 4 you build `judge` in `pipeline/score_answers.py`: a second AI model that scores each answer. It uses the model named `JUDGE_MODEL` in `.env`, with your chat provider's key and address. If `JUDGE_MODEL` is blank or missing, the judge uses your chat model. To use another model, add a line to `.env` like this:

```
JUDGE_MODEL=the-model-name
```

Once the judge is built, check how often it agrees with you:

```
python compare_scores.py
```

For each answer in `hand_scores.csv`, it asks your judge to score the same answer, using the same passages. The judge counts an answer as correct when it passes both scores. The script prints each answer where you and the judge disagree, with the judge's reasons, and adds a line to `judge_agreement.csv`. Questions your documents can't answer are left out.

## Using your own documents

1. Put your files in the `documents` folder. PDF, `.txt` and `.md` files work.
2. Write your questions in `questions.csv`. Use `sample_questions.csv` as a pattern: every value goes inside "double quotes".
3. In `settings.toml`, change `documents_folder` to `"documents"` and `questions_file` to `"questions.csv"`.
4. Run `python build_index.py`, then `python run_eval.py --label "my documents"`.

The columns in the questions file:

| Column | What goes in it |
| --- | --- |
| `id` | A short name for the question, like `q01`. |
| `question` | The question, as a person would ask it. |
| `expected_answer` | The right answer, in a sentence. |
| `expected_phrase` | Text a right answer must contain, exactly as written. Keep it short, like `$40` or `21 days`. |
| `sources` | Where the answer is found: the file name, a `#`, and the page number, like `rules.pdf#3`. If it takes two places, separate them with a semicolon. Leave it empty for a question your documents can't answer. |
| `notes` | Anything you want to remember about the question. Can be empty. |

Your repository is public, so only add documents you're allowed to share.

## Putting it online

1. Commit and push your work.
2. On Streamlit Community Cloud, create a new app from your repository. The main file is `streamlit_app.py`.
3. Open the app's settings and find Secrets. Copy these lines from your `.env` file into it, one per line. Put quotes around each value, like `LLM_MODEL = "the-model-name"`.

| Line | When to copy it |
| --- | --- |
| `LLM_API_KEY` | Always |
| `LLM_BASE_URL` | Always |
| `LLM_MODEL` | Always |
| `EMBED_MODEL` | Always |
| `PINECONE_API_KEY` | Always |
| `EMBED_API_KEY` | If it is in your `.env` file |
| `EMBED_BASE_URL` | If it is in your `.env` file |
| `PINECONE_INDEX` | If it is in your `.env` file |
| `RERANK_MODEL` | If your `search_improved` uses a reranker |

The app doesn't use `JUDGE_MODEL`: the judge only runs in `python run_eval.py`, in your dev container. Leave it out.

When you're done, Secrets looks something like this, with your own values:

```
LLM_API_KEY = "your-key"
LLM_BASE_URL = "https://openrouter.ai/api/v1"
LLM_MODEL = "google/gemma-4-26b-a4b-it:floor"
EMBED_MODEL = "qwen/qwen3-embedding-8b"
PINECONE_API_KEY = "your-pinecone-key"
```

4. Save. If a required line is missing, the app says which one.

The live app reads your chunks from Pinecone. It never builds the index, so run `python build_index.py` in your dev container whenever your documents change.

## Where an AI assistant helped

Add a line here for each part an AI coding assistant helped you build.
