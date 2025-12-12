from langgraph.graph import StateGraph, END
from llm_tutorial import llm_generate_query
from prolog_runner_node import prolog_execute

# Build the graph
workflow = StateGraph(dict)

workflow.add_node("generate_query", llm_generate_query)
workflow.add_node("run_prolog", prolog_execute)

workflow.set_entry_point("generate_query")
workflow.add_edge("generate_query", "run_prolog")
workflow.add_edge("run_prolog", END)

app = workflow.compile()

def main():
    question = input("Ask a question about college students:\n> ")

    output = app.invoke({"question": question})

    print("\nGenerated Prolog Query:")
    print(output["prolog_query"])

    print("\nResults:")
    print(output["results"])

if __name__ == "__main__":
    main()
