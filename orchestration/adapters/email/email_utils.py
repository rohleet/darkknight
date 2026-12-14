import email
import html
import ipaddress
import re

from email.header import decode_header, make_header
from email.utils import getaddresses

#regex patterns 

EMAIL_PATTERN = re.compile(
    r"""(?i)\b[A-Z0-9._%+-]+
    @
    [A-Z0-9](?:[A-Z0-9-]*[A-Z0-9])?
    (?:\.[A-Z0-9](?:[A-Z0-9-]*[A-Z0-9])?)*
    \.[A-Z]{2,}\b""",
    re.VERBOSE
)

URL_PATTERN = re.compile(
    r"""(?i)\b(?:
        # 1. Explicit schemes (including defanged hxxp / [:])
        (?:https?|hxxps?|ftp)(?:\[:\]|:)//[^\s<>"'()]+
        |
        # 2. www. prefix (including defanged [.])
        www(?:\[\.\]|\.)[^\s<>"'()]+
        |
        # 3. Bare domains & IPv4 addresses with optional paths (ignores @emails)
        (?<!@)(?:
            (?:\d{1,3}(?:\[\.\]|\.)){3}\d{1,3}
            |
            (?:[a-z0-9-]+\.)+[a-z]{2,15}
        )(?::\d{1,5})?(?:/[^\s<>"'()]*)?
    )""",
    re.VERBOSE
)

URL_ATTRIBUTES = {
    "href",
    "src",
    "action",
    "formaction",
    "cite",
    "background",
    "poster",
    "data",
    "xlink:href"
}

def decode_header_value(value: str | None) -> str:
    """Decode RFC 2047 encoded email headers."""

    if not value:
        return ""

    try:
        return str(make_header(decode_header(value)))
    except (ValueError, UnicodeError,LookupError):
        return value

"""If a malformed header specifies a fake encoding 
like =?unknown-8bit?Q?hello?=, make_header() raises a LookupError, 
which isn't caught by (ValueError, UnicodeError).
 Adding LookupError to the except tuple makes it completely crash-proof."""

"""If you parse emails using policy=policy.default, msg["Subject"] is already decoded automatically.
However, keeping decode_header_value() is still very useful if you process raw header strings,
 legacy compat32 messages, or folded/malformed headers."""

def extract_email_addresses(text: str) -> list[str]:
    """Extract unique email addresses from text."""

    if not text:
        return []

    addresses = EMAIL_PATTERN.findall(text)

    return list(dict.fromkeys(
        address.lower() for address in addresses
    ))

def extract_header_addresses(values: list[str]) -> list[str]:
    """Extract addresses from email header values."""

    if not values:
        return []

    addresses = getaddresses(values)

    return list(dict.fromkeys(
        address.lower()
        for _, address in addresses
        if address
    ))

def clean_url(url: str) -> str:
    """Remove surrounding punctuation from extracted URLs."""

    url = html.unescape(url.strip())

    url = url.rstrip(".,;:!?)]}")

    return url

# Text Utilities

def normalize_whitespace(text : str) -> str :
    """Normalize whitespace without removing line boundaries."""

    if not text or not isinstance(text,str) :
        return ""

    text = text.replace("\r\n","\n").replace("\r","\n")
    text = re.sub(r"[ \t\f\v]+"," ",text)
    text = re.sub(r"[ \t]*\n[ \t]*", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()



    