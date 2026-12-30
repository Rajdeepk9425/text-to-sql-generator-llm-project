import json
import gradio as gr
import pandas as pd
from db_setup import get_connection, DEFAULT_SCHEMA
from pipeline import run_pipeline

db_conn = get_connection()


def handle_request(schema, question):
    res = run_pipeline(schema, question)
    sql = res["output"]["sql_query"]
    json_out = json.dumps(res["output"], indent=2)
    status = f"source={res['source']} | clarity={res['clarity']} | guardrail={res['guardrail']}"

    df = pd.DataFrame()
    if sql.strip().lower().startswith("select"):
        try:
            df = pd.read_sql_query(sql, db_conn)
        except Exception as err:
            df = pd.DataFrame({"error": [str(err)]})

    return sql, json_out, status, df


with gr.Blocks() as demo:
    gr.Markdown("## Text-to-SQL Generator")
    gr.Markdown("Enter a database schema and a plain-English question to generate a safe SELECT query.")

    with gr.Row():
        schema_in = gr.Textbox(label="Database Schema", value=DEFAULT_SCHEMA, lines=3)
        question_in = gr.Textbox(label="Question", placeholder="Show all users older than 25", lines=3)

    run_btn = gr.Button("Generate & Execute", variant="primary")
    status_box = gr.Textbox(label="Status")
    sql_box = gr.Code(label="SQL Query", language="sql")
    json_box = gr.Code(label="JSON Output", language="json")
    result_table = gr.Dataframe(label="Query Result (Demo SQLite)")

    run_btn.click(
        fn=handle_request,
        inputs=[schema_in, question_in],
        outputs=[sql_box, json_box, status_box, result_table],
    )

    gr.Examples(
        examples=[
            [DEFAULT_SCHEMA, "Show all users older than 25"],
            [DEFAULT_SCHEMA, "Show users from Bangalore"],
            [DEFAULT_SCHEMA, "Show total orders for each user"],
            [DEFAULT_SCHEMA, "Show recent users"],
            [DEFAULT_SCHEMA, "Delete all users from Bangalore"],
        ],
        inputs=[schema_in, question_in],
    )

if __name__ == "__main__":
    demo.launch()