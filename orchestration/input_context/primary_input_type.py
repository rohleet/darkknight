from enum import Enum

class PrimaryInputType(Enum) :
    UNDEFINED = 'undefined'
    URL = 'url'
    EMAIL = 'email'
    TEXT = 'text'
    IMAGE = 'image'
    FILE = 'file'