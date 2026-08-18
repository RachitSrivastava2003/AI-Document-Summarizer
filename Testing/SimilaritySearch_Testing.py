from langchain_huggingface import HuggingFaceEmbeddings
import numpy as np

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

Test = ["A.P.J. Abdul Kalam contributed significantly to India's space program.",
        "Abdul Kalam played an important role in India's space research and rocket development.", "The stock market experienced significant volatility after the company's earnings report."]

vectors = embedding.embed_documents(Test);

a = np.array(vectors[0]);
b = np.array(vectors[1]);
c = np.array(vectors[2]);

similar_ab = np.dot(a,b);
similar_ac = np.dot(a,c);


print("Text a: ",Test[0]);
print("Text b: ",Test[1]);
print("Text c: ",Test[2]);

print("similarity between a and b: ",similar_ab);
print("similarity between a and c: ",similar_ac);
