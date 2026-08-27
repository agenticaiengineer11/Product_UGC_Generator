from xai_sdk import Client

from config.settings import settings


video_client = Client(
    api_key=settings.xai_api_key,
)

VIDEO_MODEL = "grok-imagine-video-1.5"