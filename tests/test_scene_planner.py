from agents.image_analyzer import ImageAnalyzer
from agents.prompt_analyzer import PromptAnalyzer
from agents.script_agent import ScriptAgent
from agents.scene_planner import ScenePlanner


def test_scene_planner():

    image_analyzer = ImageAnalyzer()

    product = image_analyzer.analyze(
        "tests/sample_product.jpg.jpeg"
    )
    prompt_analyzer = PromptAnalyzer()

    user_prompt = """
    Create a realistic 30-second TikTok UGC video.

    A young woman should demonstrate the product
    in her kitchen.

    Make the video natural, friendly, and energetic.

    Start with a strong hook, demonstrate the product
    solving a common cleaning problem, and finish
    with a CTA telling viewers to check it out.
    """

    requirements = prompt_analyzer.analyze(
        user_prompt
    )
    script_agent = ScriptAgent()

    script = script_agent.generate(
        product=product,
        requirements=requirements,
    )

    scene_planner = ScenePlanner()

    scenes = scene_planner.plan(
        product=product,
        script=script,
    )

    print("\n========== VIDEO SCENES ==========\n")

    for scene in scenes:
        print(
            scene.model_dump_json(indent=2)
        )


if __name__ == "__main__":
    test_scene_planner()