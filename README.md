# BaseNet (CLI + GUI)

BaseNet is a GitHub-ready starter repository for generating random networks (graphs) using the
Erdos–Renyi model. It includes:

- A **Python package** (`basenet`) with a clean API
- A **CLI** for scripting and pipelines
- A **GUI** (Tkinter) for interactive generation + preview
- **JSON export** for downstream tools
- **Tests** + **linting** + **GitHub Actions CI** for a professional workflow

## Requirements
- Python 3.10+
- No external dependencies (Tkinter ships with most Python builds)

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

### Launch the GUI

```bash
basenet-gui
```

### Use the CLI

```bash
basenet --nodes 25 --p 0.12 --seed 7 --out network.json
```

Output JSON example:

```json
{
  "directed": false,
  "nodes": [{"id": 0}, {"id": 1}],
  "edges": [{"src": 0, "dst": 1, "weight": null}]
}
```

## Project Structure

```text
.
├── basenet/                 # library code
│   ├── __init__.py
│   ├── generator.py         # random graph generator(s)
│   └── models.py            # dataclasses for nodes/edges/network
├── basenet_gui.py           # Tkinter GUI entrypoint
├── tests/                   # pytest tests
├── .github/workflows/ci.yml # CI (lint + test)
├── pyproject.toml           # packaging + scripts
└── README.md
```

## Professional Workflow

### Lint
```bash
pip install ruff
ruff check .
```

### Test
```bash
pip install pytest
pytest -q
```

### Build (optional)
```bash
python -m pip install build
python -m build
```

## Notes
- The GUI preview uses a simple circular layout for speed and determinism.
- For large graphs (hundreds of nodes), the preview may become visually dense; export JSON for
  analysis/visualization in specialized tooling.

## License
MIT
