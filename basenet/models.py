from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import List, Optional, Dict, Any


@dataclass(frozen=True)
class Node:
    id: int


@dataclass(frozen=True)
class Edge:
    src: int
    dst: int
    weight: Optional[float] = None


@dataclass(frozen=True)
class Network:
    nodes: List[Node]
    edges: List[Edge]
    directed: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "directed": self.directed,
            "nodes": [asdict(n) for n in self.nodes],
            "edges": [asdict(e) for e in self.edges],
        }
