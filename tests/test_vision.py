import base64

from models.vision import vision_model


def encode_image(image_path: str) -> str:
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


def test_vision():
    image_path = "tests/sample_product.jpg.jpeg"

    image_base64 = encode_image(image_path)

    message = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "Analyze this product image. "
                        "Identify the product, appearance, colors, "
                        "visible text, physical features, and likely use."
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_base64}"
                    },
                },
            ],
        }
    ]

    response = vision_model.invoke(message)

    print(response.content)


if __name__ == "__main__":
    test_vision()