def search_tool(
        query,
        retriever_function,
        vector_store,
        llm):

    results = retriever_function(
        vector_store,
        query
    )

    context = "\n".join(
        [
            result.page_content
            for result in results
        ]
    )

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the context below.

If the answer is not found
in the context, say:
"I could not find that information."

Context:
{context}

Question:
{query}

Give a short and focused answer.
"""

    response = llm.invoke(prompt)

    return response.content


def summarize_tool():

    with open(
        "data/docs.txt",
        "r",
        encoding="utf-8"
    ) as file:

        text = file.read()

    return text[:300]


def help_tool():

    return """
Available capabilities:

- Ask documentation questions
- Summarize documents
- Get help
"""