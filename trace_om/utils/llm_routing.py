"""Deprecated compatibility alias for :mod:`trace_om.llm.routing`."""

from __future__ import annotations

import sys
import warnings

from trace_om.llm import routing as _routing

warnings.warn(
    "trace_om.utils.llm_routing is deprecated; import trace_om.llm.routing instead",
    DeprecationWarning,
    stacklevel=2,
)

# A module alias, rather than copied attributes, preserves monkeypatching and
# identity for callers that still use the legacy import path.
sys.modules[__name__] = _routing
