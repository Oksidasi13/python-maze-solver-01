import os

# Cell codes in the flat grid: 0 = free, 1 = wall, 2 = visited from S,
# 3 = visited from E.  Newlines translate to wall too: rows in the block
# are already separated by one newline, so with stride = width + 1 that
# newline byte is exactly the right-hand wall of one row and the
# left-hand wall of the next.  A wall pad of width + 2 bytes at each end
# covers the top and bottom borders, so neighbour checks never need
# bounds tests and parsing is a single C-level translate.
TABLE = bytes.maketrans(b"#.SE\n", b"\x01\x00\x02\x03\x01")


def solve(block):
    width = block.find(b"\n")
    if width < 0:
        width = len(block)
    stride = width + 1
    core = block.translate(TABLE)
    pad = b"\x01" * (width + 2)
    # A list of small ints indexes faster than a bytearray here.
    grid = list(pad + core + pad)
    start = core.find(2) + width + 2
    goal = core.find(3) + width + 2
    if start < width + 2 or goal < width + 2:
        return -1

    # Bidirectional BFS, expanding the smaller frontier one level at a
    # time.  The first neighbour found in the other side's visited
    # region closes a shortest path of dist_a + dist_b + 1 moves.
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    st = stride
    g = grid
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            for cell in front_a:
                nb = cell - 1
                value = g[nb]
                if value == 0:
                    g[nb] = 2
                    append(nb)
                elif value == 3:
                    return dist_a + dist_b + 1
                nb = cell + 1
                value = g[nb]
                if value == 0:
                    g[nb] = 2
                    append(nb)
                elif value == 3:
                    return dist_a + dist_b + 1
                nb = cell - st
                value = g[nb]
                if value == 0:
                    g[nb] = 2
                    append(nb)
                elif value == 3:
                    return dist_a + dist_b + 1
                nb = cell + st
                value = g[nb]
                if value == 0:
                    g[nb] = 2
                    append(nb)
                elif value == 3:
                    return dist_a + dist_b + 1
            front_a = nxt
            dist_a += 1
        else:
            nxt = []
            append = nxt.append
            for cell in front_b:
                nb = cell - 1
                value = g[nb]
                if value == 0:
                    g[nb] = 3
                    append(nb)
                elif value == 2:
                    return dist_a + dist_b + 1
                nb = cell + 1
                value = g[nb]
                if value == 0:
                    g[nb] = 3
                    append(nb)
                elif value == 2:
                    return dist_a + dist_b + 1
                nb = cell - st
                value = g[nb]
                if value == 0:
                    g[nb] = 3
                    append(nb)
                elif value == 2:
                    return dist_a + dist_b + 1
                nb = cell + st
                value = g[nb]
                if value == 0:
                    g[nb] = 3
                    append(nb)
                elif value == 2:
                    return dist_a + dist_b + 1
            front_b = nxt
            dist_b += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    if b"\r" in data:
        data = data.replace(b"\r\n", b"\n")
    data = data.strip(b"\n")
    answers = []
    if data:
        for block in data.split(b"\n\n"):
            if block:
                answers.append(str(solve(block)))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as fh:
        if answers:
            fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
