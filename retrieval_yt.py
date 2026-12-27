from embedding_vector_store import vector_store

user_input = input("enter the question you want to search: ")
retrieval = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={"k":5}
)
retrieved_result = retrieval.invoke(user_input)
