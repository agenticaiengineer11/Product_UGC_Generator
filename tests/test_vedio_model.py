from models.video import video_client, VIDEO_MODEL


def test_video_model_connection():
    print("Video client initialized successfully.")
    print(f"Video model: {VIDEO_MODEL}")
    print(f"Client type: {type(video_client).__name__}")


if __name__ == "__main__":
    test_video_model_connection()