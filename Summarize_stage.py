import Chunking_Stage as chunking
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model = "qwen3:4b",
    temperature=0,
    think = False
)


def summarizeStage(userQuery):   
    chunks = chunking.chunking_Stage(1000,200);

    context = chunks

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

    print(response.content);