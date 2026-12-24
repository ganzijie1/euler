"""Exact dyadic moments, increment congruence and finite valuation samples."""
from flint import fmpq as Q
from math import comb
def vp(x,p):
    assert x
    c=0
    while x%p==0:
        x//=p
        c+=1
    return c
def val(t,p):
    return vp(t.numerator,p)-vp(t.denominator,p)
def check(N=380):
    primes=[3,5,7,11,13,17,19]
    BW={p:1+vp(2**(p-1)-1,p) for p in primes}
    m={p:p.bit_length()-1 for p in primes}
    vals={p:sum(Q(1,i) for i in range(1,1<<m[p])) for p in primes}
    hist={p:[] for p in primes}
    C=[Q(0)]
    F=Q(0)
    for r in range(1,N+1):
        j=r-1
        if j: C.append((sum(comb(j,i)*C[i] for i in range(j))-Q(2**(j+1),j+1))/(2**(j+1)-2))
        g=Q(-1) if r==1 else r*C[j]+(Q.bernoulli(r)*2**r/(2**r-1) if r%2==0 else 0)
        for p in primes:
            u=val((g-F)*r,p)+BW[p]
            assert u>=0 and (u==0)==(r%(p-1)==0)
            B=1<<m[p]
            vals[p]+=(-1)**j*(C[j]-Q(m[p],r))*sum(Q(1,t**r) for t in range(B,2*B))
            a=0
            while p**(a+1)<=r: a+=1
            hist[p].append(vp(vals[p].denominator,p)-r-a)
            if a>=3 and r-p**a<=a-3-len_in_base(a,p):
                assert vp(vals[p].denominator,p)==p**a+2*a+BW[p]-2
        F=g
    for p,L in hist.items():
        print(p,min(L),max(L),sum(abs(t)<=4 for t in L),len(L))
def len_in_base(a,p):
    v=0
    while p**v<a:
        v+=1
    return v
if __name__=='__main__':
    check()

