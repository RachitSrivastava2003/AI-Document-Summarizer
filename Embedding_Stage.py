import Chunking_Stage as Chunking
from langchain_huggingface import HuggingFaceEmbeddings

MODEL_NAME = "BAAI/bge-small-en-v1.5"

def embedding_Stage():
    embeddings = HuggingFaceEmbeddings(
        model_name = MODEL_NAME,
        model_kwargs = {
            "device":"cpu"
        },
        encode_kwargs = {
            "normalize_embeddings": True
        }
    )

    Chunks = Chunking.chunking_Stage(1000,200);


    vectors = embeddings.embed_documents(
        [chunk.page_content for chunk in Chunks]
    );

    return embeddings, Chunks;

# print("Vectors: ",vectors[0]);

# print("Number of Vectors: ",len(vectors));
# print("Number of Vectors dimension: ",len(vectors[0]));

# print("meta data " , Chunks[0].metadata);


# print("\n\n");
# print(vectors[0][:10]); 