from langchain_groq import ChatGroq

from config.settings import settings


llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=settings.groq_api_key,
    temperature=0.7,
)