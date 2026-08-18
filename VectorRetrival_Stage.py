import Embedding_Stage as Embedding

from langchain_community.vectorstores import FAISS

Embed,chunks = Embedding.embedding_Stage();

def vectorRetrivalStage(query):
    vector_store = FAISS.from_documents(
        chunks,Embed
    )

    # userQuery = input("Ask about pdf: ");

    result = vector_store.similarity_search(
        query,
        k = 3
    )

    revelantInformation = []

    for i , doc in enumerate(result ,start =1):
        # print("\n" + "=" * 50);
        # print(f"---------------------ResultNo: {i}-------------------------");
        # print("\n" + "=" * 50);
        # print("Result Metadata: ",doc.metadata.get("page_number"));
        # print("\n" + "=" * 50);
        # print("Result content: ",doc.metadata.get("source"));
        # print(doc.page_content)
        revelantInformation.append(f"\n Metadata \npageNumber : {doc.metadata.get("page_number")} \nSource:{doc.metadata.get("source")}\n Content :{doc.page_content}");

    return revelantInformation;