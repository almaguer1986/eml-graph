"""Shim sanity test — verify the deprecation re-export works."""
import pytest


def test_shim_imports_with_deprecation_warning():
    with pytest.warns(DeprecationWarning, match="eml-graph is deprecated"):
        import eml_graph
    assert hasattr(eml_graph, "__version__")
    assert eml_graph.__version__ == "0.2.0"
