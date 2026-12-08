# SPDX-License-Identifier: Apache-2.0
#
# Copyright DataStax, Inc.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/auth.py

from collections.abc import Iterable, Mapping
from logging import Logger
from typing import Protocol

_have_kerberos: bool
_have_puresasl: bool
log: Logger
_proxy_execute_key: str

class _SaslClient(Protocol):
    def process(self, challenge: bytes = ..., /) -> bytes | None: ...

class AuthProvider:
    def new_authenticator(self, host: str) -> Authenticator: ...

class Authenticator:
    server_authenticator_class: str | None
    def initial_response(self) -> bytes | None: ...
    def evaluate_challenge(self, challenge: bytes | None) -> bytes | None: ...
    def on_authentication_success(self, token: bytes | None) -> None: ...

class PlainTextAuthProvider(AuthProvider):
    username: str
    password: str
    def __init__(self, username: str, password: str) -> None: ...
    def new_authenticator(self, host: str) -> PlainTextAuthenticator: ...

class TransitionalModePlainTextAuthProvider:
    def __init__(self) -> None: ...
    def new_authenticator(self, host: str) -> TransitionalModePlainTextAuthenticator: ...

class SaslAuthProvider(AuthProvider):
    sasl_kwargs: dict[str, object]
    def __init__(self, **sasl_kwargs: object) -> None: ...
    def new_authenticator(self, host: str) -> SaslAuthenticator: ...

class SaslAuthenticator(Authenticator):
    sasl: _SaslClient
    def __init__(self, host: str, service: str, mechanism: str = 'GSSAPI', **sasl_kwargs: object) -> None: ...
    def initial_response(self) -> bytes | None: ...
    def evaluate_challenge(self, challenge: bytes | None) -> bytes | None: ...
DSEPlainTextAuthProvider = PlainTextAuthProvider

class DSEGSSAPIAuthProvider(AuthProvider):
    service: str
    qops: Iterable[str]
    resolve_host_name: bool
    properties: dict[str, object]
    def __init__(
        self,
        service: str = 'dse',
        qops: Iterable[str] = ...,
        resolve_host_name: bool = True,
        **properties: object,
    ) -> None: ...
    def new_authenticator(self, host: str) -> GSSAPIAuthenticator: ...

class BaseDSEAuthenticator(Authenticator):
    def get_mechanism(self) -> bytes: ...
    def get_initial_challenge(self) -> bytes: ...
    def initial_response(self) -> bytes | None: ...

class PlainTextAuthenticator(BaseDSEAuthenticator):
    username: str
    password: str
    def __init__(self, username: str, password: str) -> None: ...
    def get_mechanism(self) -> bytes: ...
    def get_initial_challenge(self) -> bytes: ...
    def evaluate_challenge(self, challenge: bytes | None) -> bytes: ...

class TransitionalModePlainTextAuthenticator(PlainTextAuthenticator):
    def __init__(self) -> None: ...

class GSSAPIAuthenticator(BaseDSEAuthenticator):
    sasl: _SaslClient
    def __init__(
        self,
        host: str,
        service: str,
        qops: Iterable[str],
        properties: Mapping[str, object] | None,
    ) -> None: ...
    def get_mechanism(self) -> bytes: ...
    def get_initial_challenge(self) -> bytes: ...
    def evaluate_challenge(self, challenge: bytes | None) -> bytes | None: ...
