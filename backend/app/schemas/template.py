from pydantic import BaseModel, ConfigDict, Field


class TemplateBase(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    description: str | None = None
    body: str = Field(min_length=10)
    is_default: bool = False


class TemplateCreate(TemplateBase):
    pass


class TemplateUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    body: str | None = None
    is_default: bool | None = None


class TemplateResponse(TemplateBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
