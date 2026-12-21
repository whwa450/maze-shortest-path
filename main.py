import os

# Fastest maze shortest path: bidirectional level-by-level BFS over a
# wall-padded bytearray. Visited cells are marked in the grid itself
# (0 = from S, 1 = from E, 35 = '#'), so a neighbour test is one
# byte compare. The smaller frontier expands first; the first time an
# expansion touches the other side's marks, da + db + 1 is the answer.


def solve(data):
    answers = []
    append = answers.append
    for block in data.split(b"\n\n"):
        if not block:
            continue
        rows = block.split(b"\n")
        if rows[-1] == b"":
            rows.pop()
        cols = len(rows[0])
        width = cols + 2
        wall_row = b"#" * width
        grid = bytearray(wall_row)
        for row in rows:
            grid += b"#"
            grid += row
            grid += b"#"
        grid += wall_row

        start = grid.find(83)  # 'S'
        end = grid.find(69)    # 'E'
        grid[start] = 0
        grid[end] = 1
        front_a = [start]
        front_b = [end]
        dist_a = 0
        dist_b = 0
        answer = -1
        w = width

        while front_a and front_b:
            if len(front_a) <= len(front_b):
                nxt = []
                add = nxt.append
                g = grid
                for cell in front_a:
                    nb = cell - w
                    v = g[nb]
                    if v > 35:
                        g[nb] = 0
                        add(nb)
                    elif v == 1:
                        answer = dist_a + dist_b + 1
                        break
                    nb = cell + w
                    v = g[nb]
                    if v > 35:
                        g[nb] = 0
                        add(nb)
                    elif v == 1:
                        answer = dist_a + dist_b + 1
                        break
                    nb = cell - 1
                    v = g[nb]
                    if v > 35:
                        g[nb] = 0
                        add(nb)
                    elif v == 1:
                        answer = dist_a + dist_b + 1
                        break
                    nb = cell + 1
                    v = g[nb]
                    if v > 35:
                        g[nb] = 0
                        add(nb)
                    elif v == 1:
                        answer = dist_a + dist_b + 1
                        break
                if answer >= 0:
                    break
                front_a = nxt
                dist_a += 1
            else:
                nxt = []
                add = nxt.append
                g = grid
                for cell in front_b:
                    nb = cell - w
                    v = g[nb]
                    if v > 35:
                        g[nb] = 1
                        add(nb)
                    elif v == 0:
                        answer = dist_a + dist_b + 1
                        break
                    nb = cell + w
                    v = g[nb]
                    if v > 35:
                        g[nb] = 1
                        add(nb)
                    elif v == 0:
                        answer = dist_a + dist_b + 1
                        break
                    nb = cell - 1
                    v = g[nb]
                    if v > 35:
                        g[nb] = 1
                        add(nb)
                    elif v == 0:
                        answer = dist_a + dist_b + 1
                        break
                    nb = cell + 1
                    v = g[nb]
                    if v > 35:
                        g[nb] = 1
                        add(nb)
                    elif v == 0:
                        answer = dist_a + dist_b + 1
                        break
                if answer >= 0:
                    break
                front_b = nxt
                dist_b += 1
        append(str(answer))
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
