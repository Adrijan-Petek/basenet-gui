from __future__ import annotations
import random
from typing import Optional
from .models import Node, Edge, Network


def generate_erdos_renyi(
    n: int,
    p: float,
    directed: bool = False,
    weighted: bool = False,
    seed: Optional[int] = None,
    w_min: float = 0.1,
    w_max: float = 1.0,
) -> Network:
    """Generate an Erdos-Renyi random graph.

    Args:
        n: Number of nodes (>= 1)
        p: Edge probability in [0, 1]
        directed: If True, edges are directed
        weighted: If True, assign random weights to edges
        seed: Random seed for reproducibility
        w_min: Minimum weight (if weighted)
        w_max: Maximum weight (if weighted)

    Returns:
        Network dataclass with nodes/edges.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    if not (0.0 <= p <= 1.0):
        raise ValueError("p must be in [0, 1]")
    if weighted and w_min > w_max:
        raise ValueError("w_min must be <= w_max")

    rng = random.Random(seed)
    nodes = [Node(i) for i in range(n)]
    edges: list[Edge] = []

    if directed:
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if rng.random() < p:
                    w = rng.uniform(w_min, w_max) if weighted else None
                    edges.append(Edge(i, j, None if w is None else round(w, 4)))
    else:
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < p:
                    w = rng.uniform(w_min, w_max) if weighted else None
                    edges.append(Edge(i, j, None if w is None else round(w, 4)))

    return Network(nodes=nodes, edges=edges, directed=directed)
