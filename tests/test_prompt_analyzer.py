from agents.prompt_analyzer import PromptAnalyzer


def test_prompt_analyzer():
    analyzer = PromptAnalyzer()

    prompt = """
    Create a realistic 30-second TikTok UGC video.
    A young woman should demonstrate the product in her kitchen.
    Make the video natural, friendly, and energetic.
    Start with a strong hook and show how the product solves
    a common cleaning problem.
    Finish with a call to action telling viewers to check it out.
    """

    result = analyzer.analyze(prompt)

    print("\n========== UGC PROMPT PROFILE ==========\n")
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    test_prompt_analyzer()