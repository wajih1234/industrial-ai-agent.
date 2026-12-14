from agents.graph import graph

questions = [
    "What is the defect rate?",
    "Bonjour, que sais-tu faire ?",
]

for question in questions:
    result = graph.invoke(
        {"messages": [("user", question)], "dataset_id": "test"},
        {"recursion_limit": 10},
    )
    print(question)
    print(result["messages"][-1].content)
    print("-" * 40)