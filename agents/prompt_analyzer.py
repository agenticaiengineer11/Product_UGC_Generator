from langchain_core.messages import HumanMessage

from app.api.schemas import UGCPromptProfile
from models.llm import llm


class PromptAnalyzer:
    """
    Analyzes a user's UGC video prompt and converts it
    into structured video requirements.
    """

    def __init__(self, model=llm):
        self.model = model

    def analyze(self, prompt: str) -> UGCPromptProfile:
        message = HumanMessage(
            content=f"""
Analyze the following user request for a product UGC video.

Extract the video requirements accurately.

Important rules:

1. Do not invent requirements that are not present.
2. Preserve the user's requested platform.
3. Preserve the requested duration.
4. Identify the requested UGC style.
5. Identify the tone.
6. Identify actor/presenter requirements.
7. Identify environment/location requirements.
8. Determine whether a hook is required.
9. Determine whether product demonstration is required.
10. Extract requested product benefits.
11. Extract the requested CTA.
12. Extract specific visual requirements.
13. Extract any other important requirements.

If a field is not specified, use a reasonable default
only when the schema requires one. Otherwise use null
or an empty list.

Return the result according to the UGCPromptProfile schema.

USER PROMPT:
{prompt}
"""
        )

        structured_model = self.model.with_structured_output(
            UGCPromptProfile
        )

        response = structured_model.invoke([message])

        return response