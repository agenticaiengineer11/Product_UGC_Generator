from langchain_core.messages import HumanMessage

from app.api.schemas import (
    ProductProfile,
    UGCPromptProfile,
    UGCScript,
)
from models.llm import llm


class ScriptAgent:
    """
    Generates a structured UGC video script using
    product information and user video requirements.
    """

    def __init__(self, model=llm):
        self.model = model

    def generate(
        self,
        product: ProductProfile,
        requirements: UGCPromptProfile,
    ) -> UGCScript:

        message = HumanMessage(
            content=f"""
Create a professional product UGC video script.

You have two sources of information:

PRODUCT PROFILE:
{product.model_dump_json(indent=2)}

USER VIDEO REQUIREMENTS:
{requirements.model_dump_json(indent=2)}

Your task is to create a complete UGC script that
follows the user's requirements while accurately
representing the product.

IMPORTANT RULES:

1. The product must remain consistent with the
   Product Profile.

2. Do not invent product features, specifications,
   claims, prices, discounts, guarantees, or results
   that are not supported by the Product Profile.

3. Follow the requested platform.

4. Follow the requested duration.

5. Follow the requested tone and UGC style.

6. Use the requested actor and environment when provided.

7. Start with a strong hook if hook_required is true.

8. Include a realistic product demonstration if
   product_demonstration is true.

9. Focus on the requested benefits.

10. Finish with the requested call to action.

11. Make the dialogue sound natural and conversational,
    like authentic UGC rather than a formal advertisement.

12. Divide the video into logical scenes.

13. Make sure the scene durations approximately add up
    to the requested total duration.

14. Every scene must contain:
    - purpose
    - visual action
    - spoken dialogue

15. Keep the dialogue realistic for the available
    speaking time.

Return the result according to the UGCScript schema.
"""
        )

        structured_model = self.model.with_structured_output(
            UGCScript
        )

        response = structured_model.invoke([message])

        return response