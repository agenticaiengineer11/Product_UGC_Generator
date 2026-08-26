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