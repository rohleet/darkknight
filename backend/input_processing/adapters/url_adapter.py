from urllib.parse import urlsplit

from backend.input_processing.adapters.base_adapter import BaseInputAdapter

from backend.input_processing.input_context.context import InputContext
from backend.input_processing.input_context.primary_input import PrimaryInput
from backend.input_processing.input_context.primary_input_type import PrimaryInputType
from backend.input_processing.input_context.analysis_metadata import AnalysisMetadata


class UrlAdapter(BaseInputAdapter):

    def adapt(
        self,
        raw_input: str,
        source: str | None = None
    ) -> InputContext:

        # 1. Validate input
        if not isinstance(raw_input, str) or not raw_input.strip():
            raise ValueError("Invalid URL input")

        original_url = raw_input

        # 2. Reject control characters before trimming
        if any(ord(char) < 32 or ord(char) == 127 for char in raw_input):
            raise ValueError("URL contains control characters")

        # 3. Normalize surrounding whitespace
        normalized_url = raw_input.strip()

        # 4. Reject remaining whitespace
        if any(char.isspace() for char in normalized_url):
            raise ValueError("URL contains whitespace")

        # 5. Normalize scheme
        scheme_prefix = normalized_url[:8].lower()

        if scheme_prefix.startswith("https://"):
            normalized_url = "https://" + normalized_url[8:]

        elif normalized_url[:7].lower() == "http://":
            normalized_url = "http://" + normalized_url[7:]

        else:
            normalized_url = "https://" + normalized_url

        # 6. Parse and validate
        try:
            parsed = urlsplit(normalized_url)

            if parsed.scheme not in ("http", "https"):
                raise ValueError("Unsupported URL scheme")

            if not parsed.hostname:
                raise ValueError("URL does not contain a hostname")

            # Validate port
            _ = parsed.port

            # 7. Extract domain
            domain = parsed.hostname.lower().rstrip(".")

            if not domain:
                raise ValueError("Invalid hostname")

        except ValueError as error:
            raise ValueError(f"Invalid URL: {error}") from error

        # 8. Construct primary input
        primary_input = PrimaryInput(
            original_content=original_url,
            input_type=PrimaryInputType.URL,
            normalized_content=normalized_url
        )

        # 9. Populate artifacts
        primary_input.artifacts.urls.append(normalized_url)
        primary_input.artifacts.domains.append(domain)

        # 10. Construct metadata
        analysis_metadata = AnalysisMetadata(
            source=source
        )

        # 11. Return context
        return InputContext(
            primary_input=primary_input,
            analysis_metadata=analysis_metadata
        )