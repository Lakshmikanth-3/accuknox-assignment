# AI Security Engineer Trainee: assignment

Lakshmikanth S

**Full written answers: [Lakshmikanth_S_Assignment.pdf](Lakshmikanth_S_Assignment.pdf)**

## Assignment 1: Python and databases

| Question | Answer |
|---|---|
| 1. Books from an API into SQLite | [books_to_sqlite.py](assignment1/books_to_sqlite.py) |
| 2. Average test score and bar chart | [student_scores.py](assignment1/student_scores.py), with a small sample API in [scores_api.py](assignment1/scores_api.py) |
| 3. CSV users into SQLite | [csv_to_sqlite.py](assignment1/csv_to_sqlite.py), with sample data in [users.csv](assignment1/data/users.csv) |
| 4. Most complex Python code | [PayWall.ai: engine.py](https://github.com/Lakshmikanth-3/PayWall.ai/blob/master/backend/app/engine.py) |
| 5. Most complex database code | [PermitDesk: 001_core.sql](https://github.com/Lakshmikanth-3/Permitdesk/blob/main/db/migrations/001_core.sql) |

How to run the scripts and tests: [assignment1/README.md](assignment1/README.md)

## Assignment 2: LLMs and vector databases

| Question | Short answer | In the PDF |
|---|---|---|
| 1. Self-rating | LLM: A, AI: A, ML: B, Deep Learning: C | Page 3 |
| 2. LLM chatbot architecture | Retrieval-augmented generation, with permissions checked in code outside the model | Pages 3 and 4 |
| 3. Vector databases | Qdrant, for searching 20 million security incidents across 500 customers | Pages 4 and 5 |

## Assignment 3: a project I am proud of

[FoolProof](https://github.com/Lakshmikanth-3/FoolProof), a hackathon game where players try to trick an AI agent that controls a wallet. Why it is hard:

1. A prompt can always be talked around, so a smart contract, not the AI, decides who gets paid.
2. A break must be provable: only an on-chain rejected payment or a pre-committed hash counts.
3. Leaks come disguised (reversed, leetspeak, base64) and must be caught without false alarms.
