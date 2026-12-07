from pydantic import BaseModel, Field

class JobPostModel(BaseModel):
    title: str = Field(description="The title of the job post")
    company: str = Field(description="The company offering the job")
    skills: list[str] = Field(description="List of required skills")
    years_exp: int = Field(gt=2, lt=4, description="Number of years of experience required")
    remote: bool = Field(default=True, strict=True, description="Whether the job is remote")