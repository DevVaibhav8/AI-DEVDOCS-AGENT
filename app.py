from src.loader import load_documents
from src.chunker import chunk_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_store
from src.ret import retrieve_documents
from src.agent import run_agent
from src.llm import get_llm

docs = load_documents()

chunks = chunk_documents(docs)

embedding_model = get_embedding_model()

llm = get_llm()

vector_store = create_vector_store(
    chunks,
    embedding_model
)


print("AI DevDocs Agent Started!")

while True:

    user_input = input("\nEnter command: ")

    if user_input == "exit":
        break

    response = run_agent(
        user_input,
        retrieve_documents,
        vector_store,
        llm
    )

    print("\nResponse:\n")

    print(response)