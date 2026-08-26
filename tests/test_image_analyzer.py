from agents.image_analyzer import ImageAnalyzer


def test_image_analyzer():
    analyzer = ImageAnalyzer()

    product = analyzer.analyze(
        "tests/sample_product.jpg.jpeg"
    )

    print("\n========== PRODUCT PROFILE ==========\n")
    print(product.model_dump_json(indent=2))


if __name__ == "__main__":
    test_image_analyzer()