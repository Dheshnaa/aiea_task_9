import os
from dotenv import load_dotenv
from openai import OpenAI
from langgraph.graph import StateGraph, END

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load your Prolog prompt template
SYSTEM_PROMPT = open("prompt_template.txt").read()

def llm_generate_query(state):
    question = state["question"]

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # modern, cheaper, still very good
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Question:\n{question}"}
        ],
        temperature=0
    )

    prolog_query = response.choices[0].message.content.strip()

    # clean output
    if prolog_query.startswith("Query:"):
        prolog_query = prolog_query.replace("Query:", "", 1).strip()

    prolog_query = prolog_query.replace("\n", " ").strip()

    return {"prolog_query": prolog_query}


