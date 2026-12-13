import email
import html
import ipaddress
import re

from html.parser import HTMLParser
from email.header import decode_header, make_header
from email.utils import getaddresses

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



    

    