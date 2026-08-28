from services.video_service import VideoGenerationService


def test_video_generation():

    service = VideoGenerationService()

    output_path = service.generate(
        image_path="tests/sample_product.jpg.jpeg",

        prompt="""
        Create a realistic vertical UGC product video.

        Keep the product visually consistent with
        the reference image.

        Use natural smartphone-style movement.
        """,

        output_path=(
            "storage/generated/"
            "test_product_video.mp4"
        ),

        duration=5,

        resolution="720p",

        aspect_ratio="9:16",
    )

    print("\n========== VIDEO GENERATED ==========\n")
    print(f"Video saved to: {output_path}")
    print(f"File exists: {output_path.exists()}")
    print(
        f"File size: "
        f"{output_path.stat().st_size} bytes"
    )


if __name__ == "__main__":
    test_video_generation()