"""Minimum spanning tree weight (or -1 if disconnected), fastest-solver entry.

Kruskal with early exit: parse all integers in C (bytes.split + map(int)),
build (u, v, w) tuples with a single zip over one iterator, sort by weight
with itemgetter (C key extraction, integer-only comparisons), then scan in
ascending order with an iterative union-find (path halving + union by size)
and stop as soon as the tree has n-1 edges. Exact Python integers throughout,
so weights up to 2**62 - 1 and totals past 2**63 are exact.
"""
import os
from operator import itemgetter

INPUT_SUFFIX = ".in"
OUTPUT_SUFFIX = ".out"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [x for x in os.listdir(in_dir) if x.endswith(INPUT_SUFFIX)][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    need = n - 1
    total = 0
    if need:
        if nums[1] < need:
            total = -1
        else:
            it = iter(nums)
            next(it)
            next(it)
            edges = list(zip(it, it, it))
            edges.sort(key=itemgetter(2))
            parent = list(range(n))
            size = [1] * n
            for u, v, w in edges:
                ru = u
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                rv = v
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += w
                    need -= 1
                    if not need:
                        break
            if need:
                total = -1

    out_name = name[: -len(INPUT_SUFFIX)] + OUTPUT_SUFFIX
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(total) + "\n")


main()
