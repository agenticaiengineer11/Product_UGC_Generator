from langchain_groq import ChatGroq

from config.settings import settings


vision_model = ChatGroq(
    model="qwen/qwen3.6-27b",
    api_key=settings.groq_api_key,
    temperature=0.2,
)