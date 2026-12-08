# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/marshal.py

from _typeshed import Incomplete

def _make_packer(format_string): ...

int64_pack: Incomplete
int64_unpack: Incomplete
int32_pack: Incomplete
int32_unpack: Incomplete
int16_pack: Incomplete
int16_unpack: Incomplete
int8_pack: Incomplete
int8_unpack: Incomplete
uint64_pack: Incomplete
uint64_unpack: Incomplete
uint32_pack: Incomplete
uint32_unpack: Incomplete
uint32_le_pack: Incomplete
uint32_le_unpack: Incomplete
uint16_pack: Incomplete
uint16_unpack: Incomplete
uint8_pack: Incomplete
uint8_unpack: Incomplete
float_pack: Incomplete
float_unpack: Incomplete
double_pack: Incomplete
double_unpack: Incomplete
v3_header_struct: Incomplete
v3_header_pack: Incomplete
v3_header_unpack: Incomplete

def varint_unpack(term): ...
def bit_length(n): ...
def varint_pack(big): ...

point_be: Incomplete
point_le: Incomplete
circle_be: Incomplete
circle_le: Incomplete

def encode_zig_zag(n): ...
def decode_zig_zag(n): ...
def vints_unpack(term): ...
def vints_pack(values): ...
def uvint_unpack(bytes): ...
def uvint_pack(val): ...
