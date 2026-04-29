from rag_pipeline import ask_question

print("Customer Support RAG Bot")
print("--------------------------")

while True:

    query = input("\nAsk your question: ")

    if query.lower() == "exit":
        break

    response = ask_question(query)

    print("\nResponse:\n")
    print(response)