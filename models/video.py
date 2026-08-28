from abc import ABC, abstractmethod
from pathlib import Path


class VideoModel(ABC):
    """
    Abstract interface for video generation.

    Any video provider used by the project should implement
    this interface.
    """

    @abstractmethod
    def generate(
        self,
        image_path: str | Path,
        prompt: str,
        output_path: str | Path,
        duration: int = 5,
        resolution: str = "720p",
        aspect_ratio: str = "9:16",
    ) -> Path:
        """
        Generate a video from an image and prompt.
        """
        raise NotImplementedError