from enum import Enum

class PrimaryInputType(str,Enum) :
    UNDEFINED = 'undefined'
    URL = 'url'
    EMAIL = 'email'
    TEXT = 'text'
    IMAGE = 'image'
    FILE = 'file'
    QR_CODE = "qr_code"