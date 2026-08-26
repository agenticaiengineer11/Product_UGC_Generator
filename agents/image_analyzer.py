from pathlib import Path

from langchain_core.messages import HumanMessage

from app.api.schemas import ProductProfile
from models.vision import vision_model


class ImageAnalyzer:
    """
    Analyzes a product image and creates a structured
    product profile for the UGC video generation pipeline.
    """

    def __init__(self, model=vision_model):
        self.model = model

    @staticmethod
    def _encode_image(image_path: str | Path) -> str:
        import base64

        image_path = Path(image_path)

        with image_path.open("rb") as image_file:
            return base64.b64encode(
                image_file.read()
            ).decode("utf-8")

    def analyze(self, image_path: str | Path) -> ProductProfile:
        image_base64 = self._encode_image(image_path)

        message = HumanMessage(
            content=[
                {
                    "type": "text",
                    "text": """
Analyze this product image carefully.

Identify the product and extract the information needed
to create a professional UGC product video.

Focus especially on:

1. Product identity
2. Physical appearance
3. Colors
4. Shape
5. Material
6. Brand
7. Visible text
8. Visible features
9. Likely usage
10. Important visual characteristics that must remain
    consistent in future AI-generated video scenes

Do not invent details that cannot reasonably be identified
from the image.

Return the analysis according to the ProductProfile schema.
""",
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": (
                            f"data:image/jpeg;base64,"
                            f"{image_base64}"
                        )
                    },
                },
            ]
        )

        structured_model = self.model.with_structured_output(
            ProductProfile
        )

        response = structured_model.invoke([message])

        return response