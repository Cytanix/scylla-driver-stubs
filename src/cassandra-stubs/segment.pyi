# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/segment.py

from _typeshed import Incomplete
from cassandra import DriverException as DriverException
from cassandra.marshal import int32_pack as int32_pack
from cassandra.protocol import read_uint_le as read_uint_le, write_uint_le as write_uint_le

CRC24_INIT: int
CRC24_POLY: int
CRC24_LENGTH: int
CRC32_LENGTH: int
CRC32_INITIAL: Incomplete

class CrcException(Exception): ...

def compute_crc24(data, length): ...
def compute_crc32(data, value): ...

class SegmentHeader:
    payload_length: Incomplete
    uncompressed_payload_length: Incomplete
    is_self_contained: Incomplete
    def __init__(self, payload_length, uncompressed_payload_length, is_self_contained) -> None: ...
    @property
    def segment_length(self): ...

class Segment:
    MAX_PAYLOAD_LENGTH: Incomplete
    payload: Incomplete
    is_self_contained: Incomplete
    def __init__(self, payload, is_self_contained) -> None: ...

class SegmentCodec:
    COMPRESSED_HEADER_LENGTH: int
    UNCOMPRESSED_HEADER_LENGTH: int
    FLAG_OFFSET: int
    compressor: Incomplete
    decompressor: Incomplete
    def __init__(self, compressor=None, decompressor=None) -> None: ...
    @property
    def header_length(self): ...
    @property
    def header_length_with_crc(self): ...
    @property
    def compression(self): ...
    def compress(self, data): ...
    def decompress(self, encoded_data, uncompressed_length): ...
    def encode_header(self, buffer, payload_length, uncompressed_length, is_self_contained) -> None: ...
    def _encode_segment(self, buffer, payload, is_self_contained) -> None: ...
    def encode(self, buffer, msg) -> None: ...
    def decode_header(self, buffer): ...
    def decode(self, buffer, header): ...
