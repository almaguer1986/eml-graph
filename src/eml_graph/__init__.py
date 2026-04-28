"""eml-graph — DEPRECATED.

This package has been consolidated into ``eml-cost`` as the
:mod:`eml_cost.graph` subpackage. The standalone distribution
will receive no further updates.

Migration:

    pip uninstall eml-graph
    pip install "eml-cost[graph]>=0.15.0"

    # then change your imports:
    # OLD:  from eml_graph import X
    # NEW:  from eml_cost.graph import X

This shim re-exports the public API from ``eml_cost.graph`` so
existing code keeps working while you migrate.
"""
from __future__ import annotations

import warnings as _warnings

_warnings.warn(
    "eml-graph is deprecated. Use `pip install \"eml-cost[graph]\"` "
    "instead. The functionality is now available at eml_cost.graph. "
    "This package will receive no further updates.",
    DeprecationWarning,
    stacklevel=2,
)

from eml_cost import graph as _impl  # noqa: E402

# Mirror the upstream public API so `from eml_graph import X` keeps
# working. We deliberately avoid `from eml_cost.graph import *`
# to keep `__all__` faithful to whatever the new home declares.
__all__ = list(getattr(_impl, "__all__", []))
for _name in __all__:
    globals()[_name] = getattr(_impl, _name)
del _name, _impl

# Override any upstream __version__ — this shim has its own version line.
__version__ = "0.2.0"
