from urllib import urlsplit

from backend.orchestration.adapters.base_adapter import BaseInputAdapter
from backend.orchestration.input_context.context import InputContext
from backend.orchestration.input_context.primary_input import PrimaryInput
from backend.orchestration.input_context.primary_input_type import PrimaryInputType
from backend.orchestration.input_context.analysis_metadata import AnalysisMetadata

class UrlAdapter(BaseInputAdapter) :

    def adapt(self, raw_input : str,source: str | None = None) -> InputContext:

        if not isinstance(raw_input,str) or not raw_input.strip() :
            raise ValueError('Invalid URL input')

        normalized_url = raw_input.strip()

        if not normalized_url.startswith(("http://", "https://")):
            normalized_url = "https://" + normalized_url

        try:
            parsed = urlsplit(normalized_url)

            if parsed.scheme not in ("http", "https") or not parsed.hostname:
                raise ValueError("Invalid URL format")

            domain = parsed.hostname.lower()
            domain = domain.rstrip(".")

        except ValueError as error:
            raise ValueError(f"Invalid URL: {error}") from error

        primary_input = PrimaryInput(
            input_type=PrimaryInputType.URL,
            Original_content=raw_input,
            normalized_content=normalized_url
        )

        primary_input.artifacts.urls.append(normalized_url)
        primary_input.artifacts.domains.append(domain)

        analysis_metadata = AnalysisMetadata(source=source)

        return InputContext(
            primary_input=primary_input,
            analysis_metadata=analysis_metadata
        )    