from _typeshed import Incomplete

log: Incomplete

class MonotonicTimestampGenerator:
    warn_on_drift: bool
    warning_threshold: int
    warning_interval: int
    lock: Incomplete
    last: int
    _last_warn: int
    def __init__(self, warn_on_drift: bool = True, warning_threshold: int = 1, warning_interval: int = 1) -> None: ...
    def _next_timestamp(self, now, last): ...
    def __call__(self): ...
    def _maybe_warn(self, now) -> None: ...
