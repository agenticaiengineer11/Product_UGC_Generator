from pydantic import BaseModel, Field


class ProductProfile(BaseModel):
    product_name: str = Field(
        description="Name or best description of the product."
    )

    category: str = Field(
        description="General product category."
    )

    appearance: str = Field(
        description="Detailed physical appearance of the product."
    )

    colors: list[str] = Field(
        default_factory=list,
        description="Main visible colors of the product."
    )

    shape: str = Field(
        description="Physical shape and form of the product."
    )

    material: str | None = Field(
        default=None,
        description="Likely material if visually identifiable."
    )

    visible_text: list[str] = Field(
        default_factory=list,
        description="Text or branding visibly present on the product."
    )

    brand: str | None = Field(
        default=None,
        description="Brand name if identifiable."
    )

    features: list[str] = Field(
        default_factory=list,
        description="Visible or strongly inferable product features."
    )

    likely_use: str = Field(
        description="Likely purpose and usage of the product."
    )

    product_identity: str = Field(
        description=(
            "Important visual characteristics that should remain "
            "consistent when generating the product in video."
        )
    )

class UGCPromptProfile(BaseModel):
    platform: str = Field(
        description="Target social media platform for the video."
    )

    duration_seconds: int = Field(
        description="Requested video duration in seconds."
    )

    video_style: str = Field(
        description="Requested visual/content style, such as UGC, testimonial, demo, or lifestyle."
    )

    tone: str = Field(
        description="Desired communication tone, such as natural, energetic, friendly, or professional."
    )

    actor: str | None = Field(
        default=None,
        description="Requested actor or presenter characteristics."
    )

    environment: str | None = Field(
        default=None,
        description="Requested location or environment."
    )

    hook_required: bool = Field(
        default=True,
        description="Whether the video should begin with a strong hook."
    )

    product_demonstration: bool = Field(
        default=True,
        description="Whether the product should be demonstrated."
    )

    benefits_focus: list[str] = Field(
        default_factory=list,
        description="Benefits or selling points requested by the user."
    )

    call_to_action: str | None = Field(
        default=None,
        description="Requested call to action."
    )

    visual_requirements: list[str] = Field(
        default_factory=list,
        description="Specific visual requirements mentioned by the user."
    )

    additional_requirements: list[str] = Field(
        default_factory=list,
        description="Other important requirements from the user's prompt."
    )

class UGCScene(BaseModel):
    scene_number: int = Field(
        description="Sequential scene number."
    )

    duration_seconds: int = Field(
        description="Duration of this scene in seconds."
    )

    purpose: str = Field(
        description="Purpose of the scene in the overall UGC video."
    )

    visual_action: str = Field(
        description="What the viewer should see happening in this scene."
    )

    dialogue: str = Field(
        description="Spoken dialogue for this scene."
    )


class UGCScript(BaseModel):
    title: str = Field(
        description="Short title for the UGC video."
    )

    total_duration_seconds: int = Field(
        description="Total duration of the complete video."
    )

    hook: str = Field(
        description="The opening hook used to capture attention."
    )

    scenes: list[UGCScene] = Field(
        description="Ordered list of scenes in the UGC video."
    )

    call_to_action: str = Field(
        description="Final call to action."
    )

class VideoScene(BaseModel):
    scene_number: int = Field(
        description="Sequential scene number."
    )

    duration_seconds: int = Field(
        description="Duration of the scene in seconds."
    )

    purpose: str = Field(
        description="Purpose of the scene in the overall video."
    )

    subject: str = Field(
        description="Main person or subject visible in the scene."
    )

    environment: str = Field(
        description="Environment or location where the scene takes place."
    )

    product_presence: str = Field(
        description="How and where the product appears in the scene."
    )

    actor_action: str = Field(
        description="Specific action performed by the actor."
    )

    product_interaction: str = Field(
        description="How the actor interacts with the product."
    )

    camera_shot: str = Field(
        description="Camera framing or shot type."
    )

    camera_movement: str = Field(
        description="Camera movement during the scene."
    )

    lighting: str = Field(
        description="Lighting characteristics."
    )

    visual_style: str = Field(
        description="Visual style of the scene."
    )

    dialogue: str = Field(
        description="Dialogue spoken during the scene."
    )

    product_consistency_constraints: str = Field(
        description=(
            "Detailed requirements for keeping the product "
            "visually consistent with the reference image."
        )
    )

    negative_visual_constraints: str = Field(
        description=(
            "Visual elements, modifications, or mistakes "
            "that must be avoided."
        )
    )


class VideoSceneList(BaseModel):
    scenes: list[VideoScene] = Field(
        description="Ordered list of all planned video scenes."
    )