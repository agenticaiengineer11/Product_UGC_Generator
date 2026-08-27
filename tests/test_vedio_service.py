from services.video_service import VideoGenerationService


def test_video_generation():

    service = VideoGenerationService()

    output_path = service.generate(
        image_path="tests/sample_product.jpg.jpeg",

        prompt="""
Create a realistic vertical UGC product video.

Show the exact product from the reference image
being naturally held by a person.

The product must remain visually consistent
with the reference image.

Use natural smartphone-style UGC cinematography,
realistic human movement, natural lighting,
and a clean home environment.

Do not change the product's shape, color,
branding, proportions, or physical identity.
""",

        output_path="storage/generated/test_product_video.mp4",

        duration=5,

        resolution="1080p",
    )

    print("\n========== VIDEO GENERATED ==========\n")
    print(f"Video saved to: {output_path}")
    print(f"File exists: {output_path.exists()}")
    print(f"File size: {output_path.stat().st_size} bytes")


if __name__ == "__main__":
    test_video_generation()