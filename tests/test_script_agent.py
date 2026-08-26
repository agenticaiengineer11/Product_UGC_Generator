from agents.image_analyzer import ImageAnalyzer
from agents.prompt_analyzer import PromptAnalyzer
from agents.script_agent import ScriptAgent


def test_script_agent():

    image_analyzer = ImageAnalyzer()
    prompt_analyzer = PromptAnalyzer()
    script_agent = ScriptAgent()
    product = image_analyzer.analyze(
        "tests/sample_product.jpg.jpeg"
    )
    user_prompt = """
    Create a realistic 30-second TikTok UGC video.
    A young woman should demonstrate the product
    in her kitchen.

    Make it natural, friendly, and energetic.

    Start with a strong hook, demonstrate how the
    product can help with a common cleaning problem,
    and finish with a CTA telling viewers to check it out.
    """

    requirements = prompt_analyzer.analyze(
        user_prompt
    )

    script = script_agent.generate(
        product=product,
        requirements=requirements,
    )

    print("\n========== UGC SCRIPT ==========\n")
    print(script.model_dump_json(indent=2))


if __name__ == "__main__":
    test_script_agent()