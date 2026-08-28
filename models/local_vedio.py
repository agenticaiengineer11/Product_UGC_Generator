from pathlib import Path

import cv2
import numpy as np

from models.video import VideoModel


class LocalTestVideoModel(VideoModel):
    """
    Free local development backend.

    This does NOT perform AI video generation.
    It creates a test MP4 from the supplied product image
    so that the rest of the pipeline can be developed
    without API credits.
    """

    def generate(
        self,
        image_path: str | Path,
        prompt: str,
        output_path: str | Path,
        duration: int = 5,
        resolution: str = "720p",
        aspect_ratio: str = "9:16",
    ) -> Path:

        image_path = Path(image_path)
        output_path = Path(output_path)

        if not image_path.exists():
            raise FileNotFoundError(
                f"Image not found: {image_path}"
            )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        image = cv2.imread(
            str(image_path)
        )

        if image is None:
            raise ValueError(
                f"Could not read image: {image_path}"
            )

        # Vertical video dimensions.
        width = 720
        height = 1280

        image = cv2.resize(
            image,
            (width, height),
        )

        fps = 24
        total_frames = duration * fps

        writer = cv2.VideoWriter(
            str(output_path),
            cv2.VideoWriter_fourcc(*"mp4v"),
            fps,
            (width, height),
        )

        for frame_number in range(total_frames):

            frame = image.copy()

            # Very small zoom effect for pipeline testing.
            scale = 1.0 + (
                0.03 * frame_number / total_frames
            )

            new_width = int(width * scale)
            new_height = int(height * scale)

            resized = cv2.resize(
                frame,
                (new_width, new_height),
            )

            x = (new_width - width) // 2
            y = (new_height - height) // 2

            frame = resized[
                y:y + height,
                x:x + width,
            ]

            if frame.shape[:2] != (height, width):
                frame = cv2.resize(
                    frame,
                    (width, height),
                )

            writer.write(frame)

        writer.release()

        return output_path