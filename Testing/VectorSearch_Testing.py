import numpy as np
import faiss
from langchain_huggingface import HuggingFaceEmbeddings

Model_Name = "BAAI/bge-small-en-v1.5"

embedding = HuggingFaceEmbeddings(
    model_name = Model_Name,
    model_kwargs = {
        "device":"cpu"
    },
    encode_kwargs = {
        "normalize_embeddings": True
    }
)

texts = [
    "A.P.J. Abdul Kalam contributed significantly to India's space program.",
    
    "Abdul Kalam played an important role in India's space research and rocket development.",
    
    "The stock market experienced significant volatility after the company's earnings report.",
    
    "India developed several important satellite launch technologies.",
    
    "Mumbai experienced heavy rainfall during the monsoon season."
]

vectors = embedding.embed_documents(texts);


vector_Arrays = np.array(vectors,dtype = "float32");

print("Number of Vectors: ",len(vectors));

dimension = vector_Arrays.shape[1];

index = faiss.IndexFlatIP(dimension);

index.add(vector_Arrays);

user_query = "What were Abdul Kalam's contributions to India's space program?";

query_vector = embedding.embed_query(user_query);
query_vector = np.array([query_vector], dtype="float32");

k = 3 
scores,indices  = index.search(query_vector,k)

for rank, (score,index) in enumerate(zip(scores[0], indices[0]), start=1):
    print(f"Rank {rank}:")
    print(f"Score: {score}")
    print(f"Text: {texts[index]}")
    print()
