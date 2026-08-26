from models.llm import llm


response = llm.invoke(
    "Explain what a UGC product video is in one sentence."
)

print(response.content)