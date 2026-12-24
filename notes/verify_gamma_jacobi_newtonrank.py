"""Exact projected ranks of explicit Jacobi families over Q."""
from math import comb,lcm,prod
from fractions import Fraction
from flint import fmpz_mat
from sympy import factorint,primerange
from verify_gamma_jacobi_newton import weights


def run(N,raw=False):
    U,V = (8*N+99)//100,92*N//100
    primes = list(primerange(2,N+2))
    bad = primes[-max(1,N//40):]
    d = len(bad)
    assert all(2*p>N+1 for p in bad)
    P = lambda s: prod(s-p for p in bad)
    factors = [None]+[factorint(i) for i in range(1,N+2)]
    H = [Fraction(0)]
    for j in range(1,N+1):
        H.append(H[-1]+Fraction(1,j))
    cols,costs = [],[]
    for J in range(U,V+1):
        w = weights(N,J,d,P)
        costs.append(sum(Fraction(abs(x),comb(N,J-r)) for r,x in enumerate(w)))
        A = sum(t*(H[N]+H[J-r]) for r,t in enumerate(w))
        b = dict.fromkeys(primes,0)
        for j in range(J+1):
            s = N+1-j
            c = (-1)**j*comb(N,j)*comb(N+J-j-d,N-d)*P(s)
            for p,v in factors[s].items():
                b[p] += c*v
        assert all(b[p]==0 for p in bad)
        cols.append(list(b.values())+[sum(w),A])
    assert len({c[-2] for c in cols})==1 and cols[0][-2]
    if raw:
        return cols,costs
    # An exact common-mass change of basis; no asymptotic CRT cost claim here.
    D = cols[0][-1].denominator
    main = [x*D for x in cols[0]]
    new = [main]
    for J,(a,b) in enumerate(zip(cols,cols[1:]),U):
        scale = lcm(*range(J-d+1,J+2))
        new.append([u+scale*(y-x) for u,x,y in zip(main,a,b)])
    assert all(c[-1].denominator==1 and c[-2]==main[-2] for c in new)
    ranks = [fmpz_mat([[int(x) for x in col[:k]] for col in new]).rank()
             for k in (len(primes),len(primes)+1,len(primes)+2)]
    assert ranks==[ranks[0]+i for i in range(3)]
    print(N,len(cols),d,ranks)
    return [[int(x) for x in col] for col in new]


if __name__=="__main__":
    for n in (60,90,120,160,240,320):
        run(n)
