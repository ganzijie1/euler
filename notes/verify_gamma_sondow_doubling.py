from math import comb, lcm
from flint import fmpz_poly, fmpz_mat
from sympy import primerange


def verify(n):
    m = 6*n-2
    h = [0]
    scale = lcm(*range(1, m+1))
    for j in range(1, m+1):
        h.append(h[-1]+scale//j)
    c = [comb(n,j)**2 for j in range(n+1)]
    w = [0]
    for k in range(n):
        w.append(w[-1]+2*c[k]*(h[n-k]-h[k]))
    assert sum(w) == scale*sum(c)
    primes = list(primerange(2,m+1))
    matrix = [[sum(c),-sum(c[k]*h[s+k] for k in range(n+1))]
              +[0]*len(primes) for s in range(m-n+1)]
    for i,p in enumerate(primes):
        q = p
        while q <= m:
            for j in range(q,m+1,q):
                for s in range(max(0,j-n),min(j,m-n+1)):
                    matrix[s][i+2] += w[j-s]
            q *= p
    assert fmpz_mat(matrix).rank() == len(primes)+2
    t = fmpz_poly([0,1])
    d = fmpz_poly(w[1:])
    prod = d*d(-t)
    norm = fmpz_poly(prod.coeffs()[::2])
    a = t*d*norm**2*(1-t)
    b, rem = divmod(a(t*t)-a,t*d)
    assert not rem and b.degree() <= m-n
    result = [sum(b[s]*r[i] for s,r in enumerate(matrix))
              for i in range(len(primes)+2)]
    assert result[1] < 0 and not any(result[:1]+result[2:])


if __name__ == "__main__":
    for order in range(1,41):
        verify(order)
    print("40 exact rank and signed rational checks passed")
