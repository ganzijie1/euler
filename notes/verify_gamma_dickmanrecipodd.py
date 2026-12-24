from math import comb, log
from sympy import primerange, n_order
from verify_gamma_dickmanrecipbinet import interpolant, value


def leading(n,p):
    e = int(n_order(4,p))
    m = 2*n-p
    r = (p-1)//2
    h = n-r
    assert r%e==0
    # Polynomial product over the duplicated squares.
    c = [1]
    for j in range(r+1,n+1):
        c = [(a-j*j*b)%p for a,b in zip(c+[0],[0]+c)]
    z = 0
    for a in range(h):
        i = n-a
        t = 0
        u = 0
        for k in range(h):
            t = (c[k]+i*i*t)%p
            if k%e==0:
                u -= t*pow(r+k,-1,p)
                if k:
                    u += t*pow(k,-1,p)
        z += (-1)**a*comb(m,a)*pow(i,m+1,p)*u
    return z%p


def check(n,exact):
    if exact:
        q = value(interpolant(n),0).denominator
    bad = []
    total = 0
    for p in primerange(n+1,2*n):
        ok = leading(n,p)!=0
        if exact:
            v = 1
            while pow(4,int(n_order(4,p)),p**(v+1))==1:
                v+=1
            assert (q%p**(v+2)==0)==ok
        if ok:
            total += 3*log(p)
        else:
            bad.append(p)
    return bad,total/n


if __name__=='__main__':
    exceptions = [(n,check(n,True)[0]) for n in range(2,65)]
    print([e for e in exceptions if e[1]],flush=True)
    for s in range(3,10):
        n = 2**s+1
        print(n,check(n,n<=129),flush=True)
