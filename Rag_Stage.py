import VectorRetrival_Stage as retrival
import Summarize_stage as summarize
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model = "qwen3:4b",
    temperature=0,
    think = False
)

userQuery = input("Ask about the pdf:");

if "summary" or "Summarize" in userQuery:
    summarize.summarizeStage(userQuery);

information = retrival.vectorRetrivalStage(userQuery);

context = "\n\n".join(info for info in information)

prompt = f"""
You are a document question-answering assistant.
Answer the user's question using only the provided context.
If the answer is not available in the document, respond with:
"The information is not available in the provided document."

Do not invent or add information.
At the end of every answer, show [source/meta].

CONTEXT:
{context}

QUESTION:
{userQuery}

ANSWER:
"""

response = llm.invoke(prompt);

print("\n")
print(response.content);