from pydantic import (
    BaseModel,
    HttpUrl,
    Field,
    ValidationError,
    field_validator,
    model_validator,
)


class JobPosting(BaseModel):
    title: str
    company: str
    url: HttpUrl
    salary_lpa: float | None = Field(default=None, ge=0)
    remote: bool = False
    location: str | None = None
    
    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str) -> str:
        value = " ".join(value.split())

        if not value:
            raise ValueError("title can't be empty")

        return value
    
    @model_validator(mode="after")
    def check_location(self):
        if not self.remote and not self.location:
            raise ValueError("location is required for on-site jobs")

        return self
    

def parse_postings(raw: list[dict]) -> tuple[list[JobPosting], list[str]]:
    valid_postings = []
    errors = []

    for index, record in enumerate(raw):
        try:
            posting = JobPosting(**record)
            valid_postings.append(posting)

        except ValidationError as error:
            first_error = error.errors()[0]

            field = first_error["loc"][0] if first_error["loc"] else "posting"
            message = first_error["msg"]

            errors.append(f"record {index}: {field}: {message}")

    return valid_postings, errors