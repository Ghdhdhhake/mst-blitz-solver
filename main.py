"""Minimum spanning tree weight solver.

Reads one graph from the only .in file in the input directory
($MAKEFUN_INPUT_DIR, else /input) and writes the exact MST total
weight -- or -1 when the graph is disconnected -- to the matching
.out file in the output directory ($MAKEFUN_OUTPUT_DIR, else /output).

Input: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Loops and parallel edges may occur.
"""

import os
from operator import itemgetter

# Sorting with a C-level key extractor compares weights only; letting
# tuple comparison fall through to the endpoints on equal weights (and
# comparing whole tuples otherwise) measured 10-30% slower.
_by_weight = itemgetter(0)


def solve(data):
    # Header first: two cheap exits need no full parse.
    nl = data.find(b"\n")
    head = data[:nl].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    nums = list(map(int, data.split()))
    # Edges as (w, u, v) tuples built by C-level zip over strided
    # slices, so list.sort() orders them by weight.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    del nums
    edges.sort(key=_by_weight)

    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    taken = 0
    for w, u, v in edges:
        # Find roots, with path halving.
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
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answer = solve(data)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    try:
        fh = open(out_path, "w")
    except FileNotFoundError:
        os.makedirs(out_dir, exist_ok=True)
        fh = open(out_path, "w")
    with fh:
        fh.write(str(answer))
        fh.write("\n")


if __name__ == "__main__":
    main()
