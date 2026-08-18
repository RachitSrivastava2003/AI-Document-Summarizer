from ollama import chat

Response = chat(
    model="qwen3:4b",
    messages=[
        {
            "role":"user",
            "content":"explain rag in 3 lines"
        }
    ]
)

print(Response.message.content)