# text-to-sql-generator-llm-project

# Text-to-SQL Generator

A natural language to SQLite query generator built using Gemini, LangChain, Redis caching, Langfuse observability, and Gradio. It helps non-technical users query databases safely without writing SQL manually.

## Problem Statement
Business users often know what data they need from a database but rely on technical teams to write SQL queries. This project takes a database schema and a plain-English question, then generates a structured, read-only SQL query along with a brief explanation—strictly using the provided schema without assuming missing tables or columns.

## Objectives
- Convert plain-English questions into valid read-only SQLite `SELECT` queries.
- Return a structured JSON output (`sql_query`, `explanation`, `tables_used`, `conditions_applied`).
- Handle missing schema details and ambiguous questions (e.g., "show recent users") safely without hallucinating.
- Block unsafe SQL operations and prompt injections using input/output guardrails.
- Speed up repeated queries with Redis caching and monitor execution with Langfuse.

## Workflow / Architecture
`User Input (Schema + Question)` → `Input Guardrail` → `Redis Cache Check` → `LangChain Parallel Analysis (Clarity + Intent)` → `Conditional Router (RunnableBranch)` → `SQL Generation / Safe Fallback` → `Output Guardrail` → `Live SQLite Execution (Gradio UI)`

## Tech Stack
- **LLM:** Google Gemini (`gemini-3.5-flash-lite`)
- **Orchestration:** LangChain (`RunnableParallel`, `RunnableBranch`, `PydanticOutputParser`)
- **Validation:** Pydantic + Custom regex-based Input/Output Guardrails
- **Caching:** Redis (`fakeredis` fallback for local runs without a live server)
- **Observability:** Langfuse
- **Database:** SQLite (demo `users` table)
- **UI:** Gradio

## Key Features
- Strict schema-grounded SQL generation using structured Pydantic output.
- Automatic detection of `clear`, `missing_schema`, `ambiguous`, and `unsafe` queries.
- Input and output guardrails blocking `DROP`, `DELETE`, `UPDATE`, `ALTER`, `INSERT`, and prompt injections.
- Repeated query caching with Redis (1-hour TTL) to avoid redundant LLM calls.
- Optional Langfuse tracing for latency and token usage monitoring.
- Interactive Gradio interface that displays the SQL query, JSON output, pipeline status, and live query results.

## Installation & Execution

1. Clone the repository and move into the project folder:
   ```bash
   git clone [https://github.com/rajdeepk9425/text-to-sql-generator-llm-project.git](https://github.com/rajdeepk9425/text-to-sql-generator-llm-project.git)
   cd text-to-sql-generator-llm-project