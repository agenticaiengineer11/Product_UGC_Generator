from pathlib import Path

from models.video import VideoModel
from models.local_video import LocalTestVideoModel


class VideoGenerationService:
    """
    Provider-independent video generation service.
    """

    def __init__(
        self,
        video_model: VideoModel | None = None,
    ):
        self.video_model = (
            video_model
            if video_model is not None
            else LocalTestVideoModel()
        )

    def generate(
        self,
        image_path: str | Path,
        prompt: str,
        output_path: str | Path,
        duration: int = 5,
        resolution: str = "720p",
        aspect_ratio: str = "9:16",
    ) -> Path:

        return self.video_model.generate(
            image_path=image_path,
            prompt=prompt,
            output_path=output_path,
            duration=duration,
            resolution=resolution,
            aspect_ratio=aspect_ratio,
        )