from dataclasses import dataclass, field
from typing import Any

@dataclass
class EmailAttachment:
    filename: str | None = None
    content_type: str | None = None
    size: int = 0
    file_path: str | None = None

@dataclass
class EmailInput :

    sender: str | None = None
    recipients: list[str] = field(default_factory=list)
    cc: list[str] = field(default_factory=list)
    bcc: list[str] = field(default_factory=list)
    reply_to: list[str] = field(default_factory=list)

    subject: str | None = None
    date: str | None = None
    message_id: str | None = None

    # Original content representations
    body_text: str = ""
    body_html: str = ""

    headers: dict[str, Any] = field(default_factory=dict)
    urls: list[str] = field(default_factory=list)

    attachments: list[EmailAttachment] = field(default_factory=list)

    input_format: str | None = None

    pass