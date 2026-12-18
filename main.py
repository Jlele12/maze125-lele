#!/usr/bin/env python3
"""Maze shortest-path solver: breadth-first search per maze, S to E.

Reads the test's mazes from /input/<id>.in (or $MAKEFUN_INPUT_DIR), one empty
line between mazes, and writes one answer line per maze (fewest moves from S
to E, or -1 when E is unreachable) to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR).

The maze's rows are joined into one bytes grid; the BFS queue holds flat cell
indices in a collections.deque and stops the moment E is taken, so the search
never runs past E on long serpentine corridors.
"""
import os
from collections import deque


def solve_maze(rows):
    R = len(rows)
    C = len(rows[0])
    grid = "".join(rows)
    s = grid.index("S")
    e = grid.index("E")

    dist = [-1] * (R * C)
    dist[s] = 0
    q = deque([s])
    while q:
        cur = q.popleft()
        if cur == e:
            return str(dist[e])
        r, c = divmod(cur, C)
        d = dist[cur] + 1
        if r > 0:
            n = cur - C
            if dist[n] == -1 and grid[n] != "#":
                dist[n] = d
                q.append(n)
        if r < R - 1:
            n = cur + C
            if dist[n] == -1 and grid[n] != "#":
                dist[n] = d
                q.append(n)
        if c > 0:
            n = cur - 1
            if dist[n] == -1 and grid[n] != "#":
                dist[n] = d
                q.append(n)
        if c < C - 1:
            n = cur + 1
            if dist[n] == -1 and grid[n] != "#":
                dist[n] = d
                q.append(n)
    return "-1"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    src = os.listdir(in_dir)[0]
    out_id = (src[:-3] + ".out") if src.endswith(".in") else src + ".out"
    text = open(os.path.join(in_dir, src)).read()
    blocks = text.split("\n\n")
    out = []
    for block in blocks:
        rows = block.split("\n")
        while rows and rows[-1] == "":
            rows.pop()
        out.append(solve_maze(rows))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_id), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
