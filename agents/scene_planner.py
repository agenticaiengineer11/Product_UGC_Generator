from langchain_core.messages import HumanMessage

from app.api.schemas import (
    ProductProfile,
    UGCScript,
    VideoSceneList,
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
    ) -> VideoSceneList:

        message = HumanMessage(
            content=f"""
You are a professional UGC video scene planner.

Your task is to convert the provided UGC script into
detailed production specifications for every scene.

PRODUCT PROFILE:
{product.model_dump_json(indent=2)}

UGC SCRIPT:
{script.model_dump_json(indent=2)}

=============================
PRODUCT CONSISTENCY
=============================

The product shown in the generated video must remain
visually consistent with the reference product.

Preserve:

- Product identity
- Shape
- Proportions
- Primary colors
- Material appearance
- Visible branding
- Visible text
- Important physical characteristics

Do not:

- Change the product into another object
- Invent product features
- Add unnecessary accessories
- Change the product's colors
- Change its physical structure
- Add fictional branding
- Add fictional text

If the product is visible in a scene, explicitly describe
how its appearance must be preserved.

=============================
SCENE PLANNING
=============================

For EVERY scene, specify:

1. Scene number
2. Duration
3. Purpose
4. Subject
5. Environment
6. Product presence
7. Actor action
8. Product interaction
9. Camera shot
10. Camera movement
11. Lighting
12. Visual style
13. Dialogue
14. Product consistency constraints
15. Negative visual constraints

The video should feel like authentic smartphone-shot
UGC content.

Use realistic human movements.

Use natural camera movement.

Keep the same actor, environment, visual style,
and product appearance consistent across scenes.

Do not introduce visual details that contradict the
Product Profile.

Return the result using the VideoSceneList schema.
"""
        )

        structured_model = self.model.with_structured_output(
            VideoSceneList
        )

        response = structured_model.invoke([message])

        return response