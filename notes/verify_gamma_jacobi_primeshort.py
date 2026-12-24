"""Search the integral kernel, then verify log, moment and residue requirements."""
from math import comb, log, lcm
from sympy import primerange, factorint
from flint import fmpz_mat, fmpq as Q, arb, ctx


def compute(p,h):
    primes = list(primerange(2,p+1))
    fac = [factorint(n) for n in range(p+2)]
    H = [Q(0)]
    for j in range(1,p+1):
        H.append(H[-1]+Q(1,j))
    cols = []
    A = []
    for s in range(h+1,p-h+1):
        j = p+1-s
        coeffs = dict.fromkeys(primes,0)
        a = Q(0)
        for n in range(s,p+2):
            x = (-1)**n*comb(p,n-1)*comb(p-1+n-s,p-1)*n
            a += x*H[n-1]
            for q,e in fac[n].items():
                coeffs[q] += x*e
        assert a==p*H[p]+p*H[j-1]+Q(s,j)
        A.append(a)
        cols.append(list(coeffs.values()))
    L = lcm(*(int(x.q) for x in A))
    C = [r+[int(a*L)] for a,r in zip(A,cols)]
    C.append([0]*len(primes)+[-L])
    scale = 1<<(5*p)
    M = fmpz_mat([[scale*x for x in row]+[int(j==i) for j in range(len(A))]
                  for i,row in enumerate(C)])
    red = M.lll()
    good = []
    for row in red.tolist():
        if any(row[:len(primes)+1]):
            continue
        z = [int(x) for x in row[len(primes)+1:]]
        a = sum(x*y for x,y in zip(z,A))
        assert a.q==1
        if int(a)%p==0:
            continue
        assert not any(sum(x*y for x,y in zip(z,r)) for r in zip(*cols))
        k = max(map(abs,z))
        S = sum(z)*p
        err = abs(S*arb.const_euler()-int(a))
        bound = arb(k)/comb(p,h)
        assert err<bound
        good.append((k,S,int(a),err,bound))
    if good:
        k,S,a,err,bound = min(good,key=lambda r:r[0])
        print(p,h,round(log(k)/p,4),round(float(bound.log()/p),4),
              round(float(err.log()/p),4),a%p,flush=True)
    else:
        print(p,h,'none',flush=True)


if __name__=='__main__':
    ctx.prec=4096
    for p in [47,61,79,101,127,151,181,211]:
        compute(p,p//5)
