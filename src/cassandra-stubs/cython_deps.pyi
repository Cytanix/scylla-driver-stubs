# SPDX-License-Identifier: Apache-2.0
#
# The corresponding source file has no file-level copyright notice.
# Copyright (C) 2026 Cytanix Ltd. (original stub contributions only)
#
# Modified by Cytanix Ltd. for scylla-driver-stubs as typing-only declarations.
# Upstream scylla-driver 3.29.13 source:
#   cassandra/cython_deps.py

from cassandra.numpy_support import numpy_available as numpy_available
from cassandra.row_parser import make_recv_results_rows as make_recv_results_rows

HAVE_CYTHON: bool

def __getattr__(name): ...
def __dir__(): ...

HAVE_NUMPY: bool
