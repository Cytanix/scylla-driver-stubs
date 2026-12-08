from typing_extensions import disjoint_base

__test__: dict[str, object]

@disjoint_base
class BytesIOReader:
    def __init__(self, buf: bytes) -> None: ...
    def __reduce__(self) -> tuple[object, ...]: ...
