from _typeshed import Incomplete

CACHING_ALL: str
CACHING_KEYS_ONLY: str
CACHING_ROWS_ONLY: str
CACHING_NONE: str

class CQLEngineException(Exception): ...
class ValidationError(CQLEngineException): ...

class UnicodeMixin:
    __str__: Incomplete
