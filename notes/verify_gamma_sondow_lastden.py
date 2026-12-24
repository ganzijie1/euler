from math import comb, lcm
from flint import nmod_mat
from sympy import primerange, prevprime


def check(n):
    p = int(prevprime(n+1))
    h = n-p
    if h*2 >= p:
        return False
    m = p*p+p
    scale = lcm(*range(1,n+1))
    harm = [0]
    for j in range(1,n+1):
        harm.append(harm[-1]+scale//j)
    w = [0]
    for j in range(n):
        w.append((w[-1]+comb(n,j)**2*(harm[n-j]-harm[j]))%p)
    inv = pow(scale//p,-1,p)
    w = [x*inv%p for x in w]
    cols = [[1]*(m-n+1)]
    rank = 1
    for q in primerange(2,m+1):
        col = [0]*(m-n+1)
        t = q
        while t<=m:
            for j in range(t,m+1,t):
                for s in range(max(0,j-n),min(j,m-n+1)):
                    col[s] += w[j-s]
            t *= q
        cols.append([x%p for x in col])
        if q <= p*p:
            rank += 1
        if q == p:
            pcol = col
    a = nmod_mat([col[:p*p-n+1] for col in cols[:rank]],p)
    assert a.rank() == rank
    coeff = [comb(n,i)**2%p for i in range(n+1)]
    r = [sum(coeff[max(0,p*p-s):])%p for s in range(m-n+1)]
    for s,x in enumerate(r):
        assert (x-pcol[s]+comb(2*h,h)-2*(s==m-n))%p == 0
    assert nmod_mat(cols+[r],p).rank() == len(cols)+1
    return True


if __name__ == "__main__":
    print("verified",sum(check(n) for n in range(3,43)))
