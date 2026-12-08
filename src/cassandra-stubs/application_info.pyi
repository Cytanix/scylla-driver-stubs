# SPDX-License-Identifier: Apache-2.0
#
# Copyright 2025 ScyllaDB, Inc.
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/application_info.py

class ApplicationInfoBase:
    def add_startup_options(self, options: dict[str, str]): ...

class ApplicationInfo(ApplicationInfoBase):
    application_name: str | None
    application_version: str | None
    client_id: str | None
    def __init__(self, application_name: str | None = None, application_version: str | None = None, client_id: str | None = None) -> None: ...
    def add_startup_options(self, options: dict[str, str]): ...
