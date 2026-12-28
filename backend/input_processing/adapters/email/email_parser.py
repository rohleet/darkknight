from html.parser import HTMLParser
import re
from email.message import Message
from email.parser import BytesParser, Parser
from email import policy

import backend.input_processing.adapters.email.email_utils as eu

IGNORED_TAGS = {
    "script",
    "style",
    "template",
    "noscript"
}

class EmailHTMLParser(HTMLParser):
    """
    Extract readable text and URL references from HTML.
    """

    BLOCK_TAGS = {
        "p", "div", "br", "hr", "li",
        "tr", "td", "th", "table",
        "h1", "h2", "h3", "h4", "h5", "h6",
        "section", "article", "header", "footer"
    }

    CSS_URL_PATTERN = re.compile(
        r"""url\(\s*['"]?(.*?)['"]?\s*\)""",
        re.IGNORECASE
    )

    def __init__(self):
        super().__init__(convert_charrefs=True)

        self.text_parts = []
        self.urls = []

        self._ignored_stack = []

    @property
    def is_ignored(self):
        return bool(self._ignored_stack)

    def handle_starttag(self, tag, attrs):

        tag = tag.lower()
        attrs = dict(attrs)

        # Extract URL-bearing attributes.
        for attribute, value in attrs.items():

            if not value:
                continue

            attribute = attribute.lower()

            if attribute in eu.URL_ATTRIBUTES:
                self.urls.append(value)

            # Extract URLs from inline CSS.
            elif attribute == "style":

                matches = self.CSS_URL_PATTERN.findall(value)

                self.urls.extend(
                    match.strip()
                    for match in matches
                    if match.strip()
                )

        if tag in IGNORED_TAGS:
            self._ignored_stack.append(tag)

        if not self.is_ignored and tag in self.BLOCK_TAGS:
            self.text_parts.append("\n")

    def handle_startendtag(self, tag, attrs):

        self.handle_starttag(tag, attrs)

        self.handle_endtag(tag)

    def handle_endtag(self, tag):

        tag = tag.lower()

        if tag in IGNORED_TAGS:

            # Remove the matching ignored tag.
            for index in range(len(self._ignored_stack) - 1, -1, -1):

                if self._ignored_stack[index] == tag:
                    del self._ignored_stack[index]
                    break

        if not self.is_ignored and tag in self.BLOCK_TAGS:
            self.text_parts.append("\n")

    def handle_data(self, data):

        if not self.is_ignored:
            self.text_parts.append(data)


# --------------------------------------------------
# Email Parser
# --------------------------------------------------

class EmailParser:
    """
    Parse different email representations.

    Supported inputs:
        - Raw MIME email
        - Header-based plain-text email
        - Body-only plain text
        - HTML email content
        - Bytes containing raw email data
    """

    def parse(self, content: str | bytes) -> dict:

        if not content:
            raise ValueError("Email content cannot be empty.")

        if isinstance(content, bytes):
            message = self._parse_bytes(content)

        elif isinstance(content, str):

            if self._looks_like_email_headers(content):
                message = self._parse_text_email(content)

            else:
                return self._parse_body_only(content)

        else:
            raise TypeError(
                "Email content must be a string or bytes."
            )

        return self._extract_email_data(message)

    # --------------------------------------------------
    # Format Detection
    # --------------------------------------------------

    @staticmethod
    def _looks_like_email_headers(content: str) -> bool:

        header_pattern = re.compile(
            r"^[A-Za-z0-9-]+\s*:",
            re.MULTILINE
        )

        first_lines = content.splitlines()[:20]

        header_count = sum(
            bool(header_pattern.match(line))
            for line in first_lines
        )

        return header_count >= 2

    # --------------------------------------------------
    # MIME Parsing
    # --------------------------------------------------

    @staticmethod
    def _parse_bytes(content: bytes) -> Message:

        return BytesParser(
            policy=policy.default
        ).parsebytes(content)

    @staticmethod
    def _parse_text_email(content: str) -> Message:

        return Parser(
            policy=policy.default
        ).parsestr(content)

    # --------------------------------------------------
    # Body-only Parsing
    # --------------------------------------------------

    def _parse_body_only(self, content: str) -> dict:

        is_html = self._looks_like_html(content)

        body_html = content if is_html else ""

        body_text = (
            self.html_to_text(content)
            if is_html
            else eu.normalize_whitespace(content)
        )

        urls = self.extract_urls(content)

        return {
            "sender": None,
            "recipients": [],
            "cc": [],
            "bcc": [],
            "reply_to": [],
            "subject": None,
            "date": None,
            "message_id": None,
            "headers": {},
            "body_text": body_text,
            "body_html": body_html,
            "urls": urls,
            "email_addresses": eu.extract_email_addresses(content),
            "attachments": [],
            "input_format": "html" if is_html else "text"
        }

    # --------------------------------------------------
    # MIME Data Extraction
    # --------------------------------------------------

    def _extract_email_data(self, message: Message) -> dict:

        headers = self._extract_headers(message)

        body_text, body_html, attachments = (
            self._extract_mime_content(message)
        )

        combined_content = "\n".join(
            part for part in (body_text, body_html) if part
        )

        urls = self.extract_urls(combined_content)

        email_addresses = eu.extract_email_addresses(
            combined_content
        )

        email_addresses.extend(
            eu.extract_header_addresses(
                [
                    value
                    for values in headers.values()
                    for value in values
                ]
            )
        )

        email_addresses = list(
            dict.fromkeys(email_addresses)
        )

        return {
            "sender": self._get_header_address(headers, "From"),
            "recipients": self._get_header_addresses(headers, "To"),
            "cc": self._get_header_addresses(headers, "Cc"),
            "bcc": self._get_header_addresses(headers, "Bcc"),
            "reply_to": self._get_header_addresses(headers, "Reply-To"),
            "subject": self._get_header_value(headers, "Subject"),
            "date": self._get_header_value(headers, "Date"),
            "message_id": self._get_header_value(headers, "Message-ID"),
            "headers": headers,
            "body_text": body_text,
            "body_html": body_html,
            "urls": urls,
            "email_addresses": email_addresses,
            "attachments": attachments,
            "input_format": "mime"
        }

    # --------------------------------------------------
    # Header Extraction
    # --------------------------------------------------

    @staticmethod
    def _extract_headers(message: Message) -> dict:

        headers = {}

        for name, value in message.items():

            decoded_value = eu.decode_header_value(value)

            headers.setdefault(name, []).append(decoded_value)

        return headers

    @staticmethod
    def _get_header_value(headers: dict, name: str):

        values = headers.get(name, [])

        return values[0] if values else None

    @staticmethod
    def _get_header_addresses(headers: dict, name: str) -> list[str]:

        return eu.extract_header_addresses(
            headers.get(name, [])
        )

    @staticmethod
    def _get_header_address(headers: dict, name: str):

        addresses = eu.extract_header_addresses(
            headers.get(name, [])
        )

        return addresses[0] if addresses else None

    # --------------------------------------------------
    # MIME Body and Attachment Extraction
    # --------------------------------------------------

    def _extract_mime_content(self, message: Message):

        body_text_parts = []
        body_html_parts = []
        attachments = []

        for part in message.walk():

            if part.is_multipart():
                continue

            content_disposition = part.get_content_disposition()

            filename = part.get_filename()

            # Handle attachments separately.
            if content_disposition == "attachment" or filename:

                payload = part.get_payload(decode=True)

                attachments.append({
                    "filename": (
                        eu.decode_header_value(filename)
                        if filename else None
                    ),
                    "content_type": part.get_content_type(),
                    "size": len(payload) if payload else 0
                })

                continue

            content_type = part.get_content_type()

            if content_type not in {
                "text/plain",
                "text/html"
            }:
                continue

            try:
                payload = part.get_content()

            except (LookupError, UnicodeError, ValueError):

                payload = part.get_payload(decode=True)

                if payload is None:
                    continue

                charset = part.get_content_charset() or "utf-8"

                payload = payload.decode(
                    charset,
                    errors="replace"
                )

            if not isinstance(payload, str):
                continue

            if content_type == "text/plain":
                body_text_parts.append(payload)

            elif content_type == "text/html":
                body_html_parts.append(payload)

        body_text = eu.normalize_whitespace(
            "\n".join(body_text_parts)
        )

        body_html = "\n".join(body_html_parts)

        # If there is no plain-text alternative,
        # derive readable text from HTML.
        if not body_text and body_html:
            body_text = self.html_to_text(body_html)

        return body_text, body_html, attachments

    # --------------------------------------------------
    # HTML Processing
    # --------------------------------------------------

    @staticmethod
    def _looks_like_html(content: str) -> bool:

        return bool(
            re.search(
                r"<\s*(?:html|body|head|div|p|a|table|span|"
                r"br|img|form|style|script)\b",
                content,
                re.IGNORECASE
            )
        )

    @staticmethod
    def parse_html(content: str) -> EmailHTMLParser:

        parser = EmailHTMLParser()

        if content:
            parser.feed(content)
            parser.close()

        return parser

    def html_to_text(self, content: str) -> str:

        parser = self.parse_html(content)

        return eu.normalize_whitespace(
            "".join(parser.text_parts)
        )

    # --------------------------------------------------
    # URL Extraction
    # --------------------------------------------------

    def extract_html_urls(self, content: str) -> list[str]:

        parser = self.parse_html(content)

        text_urls = self.extract_urls_from_text(
            "".join(parser.text_parts)
        )

        return list(dict.fromkeys(
            parser.urls + text_urls
        ))

    @staticmethod
    def extract_urls_from_text(text: str) -> list[str]:

        if not text:
            return []

        matches = eu.URL_PATTERN.findall(text)

        return list(dict.fromkeys(matches))

    def extract_urls(self, content: str) -> list[str]:

        if not content:
            return []

        text_urls = self.extract_urls_from_text(content)

        html_urls = self.extract_html_urls(content)

        return list(dict.fromkeys(
            text_urls + html_urls
        ))

class EmailHTMLParser(HTMLParser):
    """Extract hyperlinks and readable text from HTML."""

    BLOCK_TAGS = {
        "p", "div", "br", "hr", "li",
        "tr", "td", "th", "table",
        "h1", "h2", "h3", "h4", "h5", "h6",
        "section", "article", "header", "footer"
    }

    def __init__(self):
        super().__init__(convert_charrefs=True)

        self.text_parts = []
        self.urls = []
        self.in_ignored_tag = 0

    def handle_starttag(self, tag, attrs):

        attrs = dict(attrs)

        # Extract URL-bearing attributes.
        for attribute, value in attrs.items():

            if attribute.lower() in eu.URL_ATTRIBUTES and value:
                self.urls.append(value.strip())

            # Extract URLs from inline CSS.
            if attribute.lower() == "style" and value:
                self.urls.extend(
                    re.findall(
                        r"""url\(\s*['"]?(.*?)['"]?\s*\)""",
                        value,
                        re.IGNORECASE
                    )
                )

        if tag.lower() in {"script", "style", "template", "noscript"}:
            self.in_ignored_tag += 1

        if tag.lower() in self.BLOCK_TAGS:
            self.text_parts.append("\n")

    def handle_endtag(self, tag):

        if tag.lower() in {"script", "style", "template", "noscript"}:
            self.in_ignored_tag = max(0, self.in_ignored_tag - 1)

        if tag.lower() in self.BLOCK_TAGS:
            self.text_parts.append("\n")

    def handle_data(self, data):

        if not self.in_ignored_tag:
            self.text_parts.append(data)


def parse_html(content: str) -> EmailHTMLParser:
    """Parse HTML and return extracted text and URLs."""

    parser = EmailHTMLParser()

    if content:
        parser.feed(content)
        parser.close()

    return parser


def html_to_text(content: str) -> str:
    """Convert HTML content into readable text."""

    parser = parse_html(content)

    return eu.normalize_whitespace(
        "".join(parser.text_parts)
    )


def extract_html_urls(content: str) -> list[str]:
    """Extract URLs from HTML attributes and inline CSS."""

    parser = parse_html(content)

    text_urls = extract_urls_from_text(
        "".join(parser.text_parts)
    )

    return list(dict.fromkeys(
        parser.urls + text_urls
    ))

def extract_urls_from_text(text: str) -> list[str]:
    """Extract URLs from plain text."""

    if not text:
        return []

    matches = eu.URL_PATTERN.findall(text)

    return list(dict.fromkeys(
        eu.clean_url(url) for url in matches
    ))


def extract_urls(content: str) -> list[str]:
    """Extract URLs from both plain text and HTML."""

    if not content:
        return []

    urls = extract_urls_from_text(content)

    urls.extend(extract_html_urls(content))

    return list(dict.fromkeys(urls))
