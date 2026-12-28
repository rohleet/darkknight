from enum import Enum


class DetectorType(str, Enum):

    URL = "url"
    EMAIL = "email"
    IMAGE = "image"
    MESSAGE = "message"
    QR_CODE = "qr_code"
    DOCUMENT = "document"