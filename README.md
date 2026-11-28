# lingua-levenshtein

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

> Edit distance, normalized similarity and operation alignment for strings.

Part of [**Lingua Lab**](https://github.com/Sakibpedia/lingua-lab) — a family of small,
dependency-free analytical-linguistics libraries by [S M Nazmuz Sakib](https://github.com/Sakibpedia).

## Install

```bash
pip install -e .
```

No runtime dependencies — standard library only.

## Usage

```python
from lingua_levenshtein import distance, similarity, operations

print(distance("kitten", "sitting"))
print(operations("cat", "cut"))
```

## Design notes

A classic dynamic-programming matrix yields distance; a backtrack over the matrix reconstructs the minimal edit script.

## Testing

```bash
pip install -e ".[dev]"
pytest
```

4 tests included.

## License

MIT © S M Nazmuz Sakib (2026).
