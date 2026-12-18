"""ptree.c の番号付きの控え（1桁1バイト）から先を、C とは別の実装で途絶えるまで解き直す。

子は y = m*x（x >= 2）で σ_b(y) = x のもの。σ_b は gmpy2.digits の文字列から数える（足し算の繰り上がりも表も使わない）。
候補は x が s=(b-1)/gcd(m-1,b-1) の倍数（σ_b(n) ≡ n (mod b-1) から）で、x <= (b-1)*d_b(m*x) を満たすもの全部。
d_b(m*x) <= d_b(m)+d_b(x) なので、x が (b-1)*(d_b(m)+d_b(x)) を超えたら打ち切る。
段ごとの頂点数を C の記録と並べて出す。

使い方: uv run --no-project --with gmpy2 python verify_tail.py 控え(.ckpt か .ckpt2) C側の.log [並列数]
"""
import struct, sys, math
from multiprocessing import Pool
import gmpy2

B = None


def word_base(b):
    """ptree2.c と同じ選び方の 1語の基数 P=b^(J*R)。"""
    Q, J = 1, 0
    while Q * b <= 1 << 17:
        Q *= b; J += 1
    P = 1
    while P * Q < 1 << 62:
        P *= Q
    return P


def read_ckpt(fn):
    """ptree.c の .ckpt（1桁1バイト、下の桁から）か ptree2.c の .ckpt2（基数 b^k の 64 ビット語、下の語から）。"""
    f = open(fn, 'rb')
    b, L, total, n = struct.unpack('iiqq', f.read(24))
    vs = []
    P = word_base(b)
    for _ in range(n):
        d, = struct.unpack('i', f.read(4))
        if fn.endswith('.ckpt2'):
            ws = struct.unpack(f'{d}Q', f.read(8 * d))
            x = 0
            for w in reversed(ws):
                x = x * P + w
            vs.append(gmpy2.mpz(x))
        else:
            g = f.read(d)
            s = ''.join('0123456789abcdefghijklmnopqrstuvwxyz'[c] for c in reversed(g))
            vs.append(gmpy2.mpz(s, b))
    return b, L, total, vs


def digsum(y):
    s = gmpy2.digits(y, B)
    return sum(i * s.count(ch) for i, ch in enumerate('0123456789abcdefghijklmnopqrstuvwxyz'[:B]) if i)


def ndig(x):
    return len(gmpy2.digits(x, B))


def children(m):
    M = B - 1
    s = M // math.gcd(int(m % M) - 1, M)
    dm = ndig(m)
    out = []
    x = s
    while x <= M * (dm + ndig(x)):
        if x >= 2:
            y = m * x
            if digsum(y) == x:
                out.append(y)
        x += s
    return out


def init(b):
    global B
    B = b


def main():
    fn, logfn = sys.argv[1], sys.argv[2]
    npar = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    b, L, total, cur = read_ckpt(fn)
    clog = {}
    for line in open(logfn):
        f = line.split()
        if f and f[0] == 'L':
            clog[int(f[1])] = int(f[3])          # 同じ段が二度あれば後のほう
    init(b)
    print(f"基数 {b}、段 {L} から（頂点 {len(cur)}）", flush=True)
    with Pool(npar, initializer=init, initargs=(b,)) as pool:
        while cur:
            nxt = [y for ys in pool.map(children, cur, chunksize=1) for y in ys]
            L += 1
            total += len(nxt)
            c = clog.get(L)
            print(f"L {L} n {len(nxt)} total {total} C側 {c} {'一致' if c == len(nxt) else '★不一致'}", flush=True)
            cur = nxt
    print(f"途絶えた: 高さ {L - 1}、頂点の総数 {total}", flush=True)


if __name__ == '__main__':
    main()
