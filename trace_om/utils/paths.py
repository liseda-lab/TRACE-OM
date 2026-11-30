"""Deprecated compatibility exports for :mod:`trace_om.utils.graph_search`."""

import warnings

warnings.warn(
    "trace_om.utils.paths was renamed to trace_om.utils.graph_search; update imports before TRACE-OM 2.1",
    DeprecationWarning,
    stacklevel=2,
)

from trace_om.utils.graph_search import *  # noqa: E402,F401,F403
