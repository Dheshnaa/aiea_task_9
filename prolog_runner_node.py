from prolog_runner import run_query

def prolog_execute(state):
    query = state["prolog_query"]
    results = run_query(query)
    return {"results": results}
