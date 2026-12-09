from pydantic import BaseModel, Field, field_validator

class JobPostModel(BaseModel):
    title: str = Field(description="The title of the job post")
    company: str = Field(description="The company offering the job")
    skills: list[str] = Field(description="List of required skills")
    years_exp: int | None = Field(default=None, description="Number of years of experience required")
    remote: bool = Field(strict=True, description="Whether the job is remote")

    @field_validator("skills")
    @classmethod
    def validate_skills(cls, v):
        if not v:
            raise ValueError("Skills list cannot be empty")
        return v