from pydantic import BaseModel, Field, ConfigDict

class AnalysisRequest(BaseModel) :

    model_config = ConfigDict(extra="forbid")

    content: str = Field(
        ...,
        min_length=1,
        description="Input content to analyse"
    )

class URLAnalysisRequest(AnalysisRequest):
    pass


class EmailAnalysisRequest(AnalysisRequest):
    pass


class TextAnalysisRequest(AnalysisRequest):
    pass