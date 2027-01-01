from enum import Enum


class DetectorType(str, Enum):

    UNDEFINED = 'undefined'
    URL = "url"
    EMAIL = "email"
    IMAGE = "image"
    TEXT = 'text'
    QR_CODE = "qr_code"
    FILE = 'file'