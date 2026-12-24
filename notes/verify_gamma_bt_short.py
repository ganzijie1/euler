"""Finite harmonic interpolation examples with exact integer equations."""
from math import prod, gcd, lcm, log
from flint import fmpq as Q, fmpz_mat, arb, ctx
from sympy import primerange, factorint


def columns(p):
    N = p-1
    n = N//2
    factors = {k: factorint(k) for k in range(1, N+1)}
    S = [k for k in factors if all(3*q <= N for q in factors[k])]
    last = S[n-1]
    while last % 4 != 2 or last not in S:
        last += 1
        if last > N:
            raise ValueError("no admissible end node")
    I = S[:n-1]+[last]
    J = [k for k in S if k not in I]
    assert min(J)>n
    h = {i: Q.harmonic(i)-Q(1,2*i) for i in S}
    primes = list(primerange(2, N//3+1))
    values, logs = [], []
    base = {i:Q(i**N,prod(i*i-j*j for j in I if j!=i)) for i in I}
    for k in J:
        w = {i:x/(i*i-k*k) for i,x in base.items()}
        w[k] = Q(k**N,prod(k*k-i*i for i in I))
        assert sum(w.values())==1
        values.append(sum(w[i]*h[i] for i in w))
        logs.append([sum((w[i]*factors[i].get(q,0) for i in w),Q(0)) for q in primes])
    return values, list(zip(*logs))


def integral(row):
    d = lcm(*(int(x.q) for x in row))
    nums = [int(x*d) for x in row]
    return nums, d


def solutions(values, logs):
    n = len(values)
    M = fmpz_mat([[int(i==j) for i in range(n)] for j in range(n)])
    for row in logs+[values]:
        nums, d = integral(row)
        col = M*fmpz_mat(n,1,nums)
        entries = [int(x) for x in col.entries()]
        common = gcd(*entries)
        if not common:
            continue
        _, U = fmpz_mat(len(entries),1,[x//common for x in entries]).hnf(transform=True)
        rows = (U*M).tolist()
        if row is values:
            rows[0] = [x*(d//gcd(common,d)) for x in rows[0]]
        else:
            rows = rows[1:]
        if not rows:
            return []
        M = fmpz_mat(rows).lll()
    return M.tolist()


def lower_bound(p, values, logs, H):
    g, a, b = map(int, (H[0,0], H[0,1], H[1,1]))
    assert g>0 and b>0
    e = [arb.const_euler()-x for x in values]
    for q, row in zip(primerange(2,(p-1)//3+1), logs):
        for i, x in enumerate(row):
            e[i] += arb(q).log()*x
    assert all(x>0 for x in e)
    limit = max(x.upper() for x in e)
    t = (g*arb.const_euler()-a)/b
    x = t
    best = arb(b)/limit
    u,v,w,y = 0,1,1,0
    while True:
        k = int(x.floor().unique_fmpz())
        u,v = v,u+k*v
        w,y = y,w+k*y
        if arb(g*y)>best:
            return g,a,b, (best.log()/(p-1)).str(8)
        cost = max(arb(g*y),abs(y*t-v)*b/limit)
        best = min(cost,best)
        x = 1/(x-k)


def run(p):
    values, logs = columns(p)
    rows = solutions(values, logs)
    found = []
    images = []
    zeros = 0
    for row in rows:
        c = list(map(int,row))
        A = sum(x*y for x,y in zip(c,values))
        B = sum(c)
        assert all(sum(x*y for x,y in zip(c,r))==0 for r in logs)
        assert A.q==1 and B%p==0
        images.append([B,int(A)])
        if not A and not B:
            zeros += 1
        if int(A)%p:
            W = sum(map(abs,c))
            err = abs(B*arb.const_euler()-int(A))
            assert err>0
            found.append((log(W)/(p-1),float(err.log()/(p-1)),log(abs(B))/(p-1) if B else 0))
    H = fmpz_mat(images).hnf()
    index = abs(int(H[0,0]*H[1,1]))
    return (p,len(rows),zeros,tuple(round(v,5) for v in min(found)) if found else None,
            round(log(index)/(p-1),5) if index else None, lower_bound(p,values,logs,H))


if __name__ == "__main__":
    import sys
    ctx.prec = 4096
    for p in map(int,sys.argv[1:]):
        print(*run(p),flush=True)
