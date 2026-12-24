"""Affine four-dimensional minimum for the three-scale Euler tail."""
from itertools import product
from math import factorial
from flint import arb, ctx, fmpz_mat, fmpq_mat


def odd(n):
    return n // (n & -n)


def nearest(q):
    return (2*int(q.p)+int(q.q))//(2*int(q.q))


def run(a, m):
    A, B = odd(factorial(a)), odd(factorial(m-1))
    modulus = A*B
    def residue(b):
        value = 1
        inv = pow(-b, -1, modulus)
        for i in range(a+m, 0, -1):
            value = (1+i*inv*value) % modulus
        return value
    t1,t2,t3 = map(residue, (1,2,4))
    ctx.prec = 3*modulus.bit_length()+150
    K = 1 << 100
    e = arb(1).exp()
    f,g,h = [-arb(-b).ei() for b in (1,2,4)]
    weights = [-e*(f-2*g+h), -1/e, 1/(4*e**3), -e*f]
    def rounded(v):
        z = int((v*K*B).mid().floor().unique_fmpz())
        assert abs(v*K*B-z) < 2
        return z
    p,q,r,s = map(rounded,weights)
    scale = K*A**3
    L = fmpz_mat([[scale,scale*t2,scale*t3,p+q*t2+r*t3+K*B*t1],
                  [0,scale*modulus,0,q*modulus],
                  [0,0,scale*modulus,r*modulus],
                  [0,0,0,K*B*modulus]]).lll()
    W = L.tolist()
    inv = fmpq_mat(L).inv()
    offset = B*(s+K*B*t1)
    base = [nearest(-offset*inv[3,j]) for j in range(4)]
    def vector(co):
        return [sum(v*int(W[i][j]) for i,v in enumerate(co))+(offset if j==3 else 0)
                for j in range(4)]
    initial = vector(base)
    unit = B*scale
    limit = max(map(abs,initial))*2+unit//1000
    ranges = []
    for j in range(4):
        bound = int(sum(abs(inv[i,j]) for i in range(4))*limit)+2
        ranges.append(range(-bound,bound+1))
    best = None
    for delta in product(*ranges):
        row = [initial[j]+sum(delta[i]*int(W[i][j]) for i in range(4)) for j in range(4)]
        if max(map(abs,row)) > limit:
            continue
        u,v2,v3 = [w//scale for w in row[:3]]
        v1,rem = divmod(row[3]-p*u-q*v2-r*v3-s*B,K*B)
        assert not rem and (v1-t1*(u+B))%modulus == (v2-t2*u)%modulus == (v3-t3*u)%modulus == 0
        real = (v1+sum(z*w for z,w in zip((u,v2,v3,B),weights)))/A**3
        first = arb(max(abs(u),abs(v2),abs(v3)))/B
        assert first > arb("0.14") or abs(real) > arb("0.14")
        norm = max(first, abs(real))
        if best is None or norm < best:
            best = norm
    assert (best+(6*best+2)/K)*unit < limit
    assert best > arb('0.04')
    return float(best)


if __name__ == "__main__":
    for t in (13,14,15):
        output = [(run(a,t*a//4),a) for a in range(8,101,4)]
        print(t, min(output),max(output),flush=True)
