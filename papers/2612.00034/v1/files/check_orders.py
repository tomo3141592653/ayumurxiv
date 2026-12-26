"""Compares the orders of vanishing of P_{i,j,S} = z^a (1-z)^b R at z=0 and z=1 with formula (5) of the paper:
a = min(2 delta + 2, delta + 4),  b = 6|S| + 6 + min_T [ per(T) + 2 |T minus (S + i + j)| ],
delta = lattice distance of i and j, T = connected sets of cells containing i and j, per = boundary edges.
Also checks R(0)>0 and R(1)>0.   usage: python check_orders.py"""
import itertools
import vertical
from cert import strip


def connected_sets(Lx, Ly):
    n = Lx * Ly
    nb = {c: [d for d in range(n) if abs(c // Ly - d // Ly) + abs(c % Ly - d % Ly) == 1] for c in range(n)}
    out = []
    for T in range(1, 2**n):
        cells = [c for c in range(n) if T >> c & 1]; seen = {cells[0]}; todo = [cells[0]]
        while todo:
            c = todo.pop()
            for d in nb[c]:
                if T >> d & 1 and d not in seen:
                    seen.add(d); todo.append(d)
        if len(seen) == len(cells):
            per = sum(4 - sum(1 for d in nb[c] if T >> d & 1) for c in cells)
            out.append((T, per))
    return out


total = 0
for Lx, Ly, D in [(2, 1, 1), (3, 1, 1), (4, 1, 1), (5, 1, 1), (6, 1, 1), (2, 2, 1), (3, 2, 1), (3, 1, 2), (4, 1, 2), (2, 2, 2), (4, 1, 3)]:
    n = Lx * Ly; Z, _ = vertical.allZ(Lx, Ly, D); cs = connected_sets(Lx, Ly); ok = True; cnt = 0
    for i in range(n):
        for j in range(i + 1, n):
            delta = abs(i // Ly - j // Ly) + abs(i % Ly - j % Ly)
            for S in range(2**n):
                if S >> i & 1 or S >> j & 1:
                    continue
                P = Z[S | 1 << i | 1 << j] * Z[S] - Z[S | 1 << i] * Z[S | 1 << j]
                a, b, R = strip(P); A = S | 1 << i | 1 << j
                e = min(per + 2 * bin(T & ~A).count('1') for T, per in cs if T >> i & 1 and T >> j & 1)
                good = a == min(2 * delta + 2, delta + 4) and b == 6 * bin(S).count('1') + 6 + e and R(0) > 0 and R(1) > 0
                ok &= good; cnt += 1
    total += cnt
    print(f"{Lx}x{Ly}, {D} layer(s): formula (5) and R(0)>0, R(1)>0 hold for all {cnt} triples: {ok}", flush=True)
print("triples checked:", total)
