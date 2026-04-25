# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.0] — 2026-04-25 — Initial release

Equivalence-class graph over corpora of SymPy expressions. Clusters
nodes by Pfaffian fingerprint axes; renders to Graphviz DOT format;
optionally pulls names from `eml_discover.identify` and edges from
`eml_rewrite.path`.

### Highlights

- **`build_graph(corpus)`** — accept any iterable of SymPy
  expressions or sympify-able strings; deduplicate by Python
  equality; cluster by `eml_cost.fingerprint_axes`. Forgiving on
  parse failures (skipped silently — useful for noisy 10K-expression
  scrapes).
- **`to_dot(graph)`** — emit Graphviz DOT source. Each equivalence
  class becomes a labelled subgraph (cluster). With
  `include_edges=True`, edges within each class are computed via
  `eml_rewrite.path` (O(n²) per class — slow on large clusters; use
  for focused, small graphs).
- **`label_with_discover=True`** — when `eml-discover` is installed,
  nodes matching a registry formula get the canonical name as their
  label. Silently no-ops when `eml-discover` is missing.
- **`EquivalenceGraph`** — read-only API: `num_nodes`,
  `num_classes`, `class_sizes`, `class_of(idx)`,
  `members_of(axes)`, `find_path(from_idx, to_idx)`.

### Substrate

| Primitive | Provided by | Used for |
|---|---|---|
| `fingerprint`, `fingerprint_axes` | eml-cost 0.2.0 | cluster keying |
| `path` | eml-rewrite 0.4.0 | optional edges |
| `identify` | eml-discover 0.2.0 (optional) | node labels |

### Tests
- 14 unit tests across `tests/test_build.py` (10) +
  `tests/test_render.py` (4). All passing on Python 3.10+. mypy
  strict clean.

### Status
Beta. Patent pending. Public release follows paper publication.
