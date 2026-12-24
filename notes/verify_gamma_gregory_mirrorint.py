from check_gamma_gregory_mirrorint import build, weighted
from flint import fmpq as Q
from sympy import factorint, primerange
from math import comb, factorial
from collections import Counter


def check(p):
    n=p-1
    lo=(n+3)//4
    w,s=weighted(*build(n,lo),n,lo)
    good=[]
    for i,row in enumerate(w.tolist()):
        q=int(2*sum(row))
        b=int(s[i,0])
        if not q:
            continue
        assert q%p==0 and (b+q//p)%p==0
        assert all(q%r==0 for r in primerange((p+3)//2,p))
        if q%(p*p)==0:
            continue
        v={x:int(c) for m,c in enumerate(row,lo) for x in (m,p-m) if c}
        fac=Counter()
        for m,c in v.items():
            for r,k in factorint(m).items():
                fac[r]+=c*k
        assert not any(fac.values())
        # Divide by -log(1-z)/z independently of the reciprocal used in build.
        coeff=[]
        partial=Q(0)
        for k in range(2*n+1):
            a=(-1)**k*sum(c*comb(m-1,k) for m,c in v.items() if k<m)
            value=Q(a)-sum(coeff[k-j]/(j+1) for j in range(1,k+1))
            coeff.append(value)
            if k:
                partial-=value/k
            if k in (n,p):
                assert partial==b
        rem=sum(Q(abs(c)*factorial(2*n-m)*factorial(m-2),
                  9*(2*n+1)*factorial(2*n-1)) for m,c in v.items())
        err=partial-b
        assert abs(err)>rem
        good.append((abs(err)+rem,q//p%p,b%p,float(err),float(rem)))
    bound,residue,bmod,error,radius=min(good)
    print(p,residue,bmod,error,radius,flush=True)


if __name__=='__main__':
    for p in (227,263,307,317):
        check(p)
