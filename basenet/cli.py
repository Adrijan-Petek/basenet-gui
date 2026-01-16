from __future__ import annotations
import argparse
import json
from .generator import generate_erdos_renyi


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="basenet", description="BaseNet: random network generator (CLI)")
    p.add_argument("--nodes", type=int, default=20, help="Number of nodes")
    p.add_argument("--p", type=float, default=0.15, help="Edge probability in [0,1]")
    p.add_argument("--directed", action="store_true", help="Generate a directed graph")
    p.add_argument("--weighted", action="store_true", help="Assign random weights to edges")
    p.add_argument("--seed", type=int, default=None, help="Random seed")
    p.add_argument("--out", type=str, default="", help="Write JSON to file (default: stdout)")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    net = generate_erdos_renyi(
        n=args.nodes,
        p=args.p,
        directed=args.directed,
        weighted=args.weighted,
        seed=args.seed,
    )
    payload = json.dumps(net.to_dict(), indent=2)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(payload + "\n")
    else:
        print(payload)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
