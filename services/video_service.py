from pathlib import Path
import base64

from models.video import video_client, VIDEO_MODEL


class VideoGenerationService:
    """
    Handles image-to-video generation using xAI Grok Imagine Video.
    """

    def __init__(self, client=video_client):
        self.client = client

    def generate(
        self,
        image_path: str | Path,
        prompt: str,
        output_path: str | Path,
        duration: int = 5,
        resolution: str = "1080p",
        aspect_ratio: str = "9:16",
    ) -> Path:

        image_path = Path(image_path)
        output_path = Path(output_path)

        if not image_path.exists():
            raise FileNotFoundError(
                f"Product image not found: {image_path}"
            )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        # Convert local image to a base64 data URI.
        image_bytes = image_path.read_bytes()

        encoded_image = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        image_url = (
            f"data:image/jpeg;base64,{encoded_image}"
        )

        response = self.client.video.generate(
            model=VIDEO_MODEL,
            prompt=prompt,
            image_url=image_url,
            duration=duration,
            aspect_ratio=aspect_ratio,
            resolution=resolution,
        )

        video_url = response.url

        # Download generated video.
        import requests

        video_response = requests.get(
            video_url,
            timeout=120,
        )

        video_response.raise_for_status()

        output_path.write_bytes(
            video_response.content
        )

        return output_path