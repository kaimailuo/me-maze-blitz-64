import os

def bfs(block, w, s, e):
    # plain layered BFS over the flat block; newline column acts as a wall
    n = len(block)
    pad = w
    g = bytearray(b'#' * pad) + bytearray(block) + bytearray(b'#' * pad)
    g = g.replace(b'\n', b'#')
    s += pad; e += pad
    g[s] = 35
    cur = [s]
    d = 0
    while cur:
        d += 1
        nxt = []
        app = nxt.append
        for p in cur:
            for q in (p - 1, p + 1, p - w, p + w):
                if g[q] != 35:
                    if q == e:
                        return d
                    g[q] = 35
                    app(q)
        cur = nxt
    return -1

def solve(data):
    out = []
    pos = 0
    nl = data.index(b'\n', pos)
    t = int(data[pos:nl]); pos = nl + 1
    tr = bytes.maketrans(b'.SE#\n', b'11100')
    for _ in range(t):
        nl = data.index(b'\n', pos)
        r, c = data[pos:nl].split(); r = int(r); c = int(c)
        pos = nl + 1
        w = c + 1
        end = pos + r * w
        block = data[pos:end]
        pos = end
        s = block.index(b'S'); e = block.index(b'E')
        # bit i = cell i in block (row stride w, newline column is wall)
        mask = int(block.translate(tr)[::-1], 2)
        f = 1 << s
        g = 1 << e
        vs = f; ve = g
        mask &= ~(f | g)
        d = 0
        ans = -1
        lim = r + c + 60
        while True:
            if d > lim:
                ans = bfs(block, w, s, e); break
            # expand smaller side
            if f.bit_count() <= g.bit_count():
                n = ((f << 1) | (f >> 1) | (f << w) | (f >> w))
                if n & ve:
                    ans = d + 1; break
                n &= mask
                if not n: break
                mask ^= n; vs |= n; f = n
            else:
                n = ((g << 1) | (g >> 1) | (g << w) | (g >> w))
                if n & vs:
                    ans = d + 1; break
                n &= mask
                if not n: break
                mask ^= n; ve |= n; g = n
            d += 1
        out.append(str(ans))
    return '\n'.join(out) + '\n'

def main():
    ind = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outd = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    for name in os.listdir(ind):
        if name.endswith('.in'):
            with open(os.path.join(ind, name), 'rb') as fh:
                data = fh.read()
            res = solve(data)
            with open(os.path.join(outd, name[:-3] + '.out'), 'w') as fh:
                fh.write(res)

main()
