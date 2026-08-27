from langchain_core.messages import HumanMessage

from app.api.schemas import (
    ProductProfile,
    UGCScript,
    VideoScene,
)
from models.llm import llm


class ScenePlanner:
    """
    Converts a UGC script into detailed production-ready
    video scene specifications.
    """

    def __init__(self, model=llm):
        self.model = model

    def plan(
        self,
        product: ProductProfile,
        script: UGCScript,
    ) -> list[VideoScene]:

        message = HumanMessage(
            content=f"""
You are a professional UGC video scene planner.

Create detailed production specifications for every
scene in the provided UGC script.

PRODUCT PROFILE:
{product.model_dump_json(indent=2)}

UGC SCRIPT:
{script.model_dump_json(indent=2)}

IMPORTANT PRODUCT CONSISTENCY RULES:

1. The product must remain visually consistent with
   the Product Profile in every scene.

2. Never change the product's:
   - identity
   - shape
   - proportions
   - primary colors
   - visible branding
   - visible text
   - important physical characteristics

3. Do not invent product features.

4. Do not change the product into another object.

5. If the product is visible, explicitly describe how
   it should appear.

6. Product consistency is more important than adding
   unnecessary visual creativity.

SCENE PLANNING REQUIREMENTS:

For every script scene determine:

- subject
- environment
- product presence
- actor action
- product interaction
- camera shot
- camera movement
- lighting
- visual style
- dialogue
- product consistency constraints
- negative visual constraints

Make the scenes feel like authentic smartphone-shot
UGC content rather than a traditional studio commercial.

Use realistic human actions and natural camera movement.

Keep each scene's visual specification consistent
with the overall script.

Return the scenes as a list of VideoScene objects.
"""
        )

        structured_model = self.model.with_structured_output(
            list[VideoScene]
        )

        response = structured_model.invoke([message])

        return response