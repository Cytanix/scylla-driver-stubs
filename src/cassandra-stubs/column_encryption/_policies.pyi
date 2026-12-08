from cassandra.cqltypes import _CassandraType
from cassandra.policies import ColDesc
from _typeshed import Incomplete
from cassandra.cqltypes import _cqltypes as _cqltypes
from cassandra.policies import ColumnEncryptionPolicy as ColumnEncryptionPolicy
from typing import NamedTuple

log: Incomplete
AES256_BLOCK_SIZE: int
AES256_BLOCK_SIZE_BYTES: Incomplete
AES256_KEY_SIZE: int
AES256_KEY_SIZE_BYTES: Incomplete

class ColData(NamedTuple):
    key: bytes
    type: type[_CassandraType]

class AES256ColumnEncryptionPolicy(ColumnEncryptionPolicy):
    mode: Incomplete
    iv: bytes
    coldata: dict[ColDesc, ColData]
    ciphers: Incomplete
    def __init__(self, iv: bytes | None = None) -> None: ...
    def encrypt(self, coldesc: ColDesc, obj_bytes: bytes) -> bytes: ...
    def decrypt(  # pyright: ignore[reportIncompatibleMethodOverride]
        self,
        coldesc: ColDesc,
        bytes: bytes,
    ) -> bytes: ...
    def add_column(self, coldesc: ColDesc, key: bytes, type: str) -> None: ...  # type: ignore[override]
    def contains_column(self, coldesc: ColDesc) -> bool: ...
    def encode_and_encrypt(self, coldesc: ColDesc, obj: object) -> bytes: ...
    def cache_info(self): ...
    def column_type(self, coldesc: ColDesc) -> type[_CassandraType]: ...
    def _get_cipher(self, coldesc, iv=None): ...
    @staticmethod
    def _build_cipher(key: bytes, iv: bytes): ...
