from math import lcm
from sympy import primerange, factorint
from scipy.optimize import linprog
from flint import fmpq_mat as R


def solve(n,low):
    assert n%2==0
    ms=list(range(low,n//2+1))
    fac=[factorint(m*(n+1-m)) for m in ms]
    sign=[(-1)**(m-1) for m in ms]
    rows=[[f.get(p,0)*s for f,s in zip(fac,sign)] for p in primerange(2,n+1)]
    rhs=[0]*len(rows)+[1]
    for direction in (1,-1):
        opt=linprog([direction*x for x in sign],A_eq=rows+[[1]*len(ms)],b_eq=rhs)
        if not opt.success or opt.fun>=-1e-9:
            continue
        idx=[i for i,x in enumerate(opt.x) if x>1e-9]
        a=R([[row[i] for i in idx] for row in rows])
        rr,r=a.rref()
        assert r==len(idx)-1
        piv=[next(j for j in range(r+1) if rr[i,j]) for i in range(r)]
        col=next(j for j in range(r+1) if j not in piv)
        mult=lcm(*(int(rr[i,col].q) for i in range(r)))
        v={ms[idx[col]]:sign[idx[col]]*mult}
        for i in range(r):
            v[ms[idx[piv[i]]]]=-sign[idx[piv[i]]]*int(rr[i,col]*mult)
        assert all(w*(-1)**(m-1)>0 for m,w in v.items())
        assert sum(v.values())*direction<0
        assert all(sum(v.get(m,0)*f.get(p,0) for m,f in zip(ms,fac))==0
                   for p in primerange(2,n+1))
        yield v


if __name__=='__main__':
    for n in range(12,402,2):
        both=list(solve(n,(n+3)//4))
        if both:
            print(n,both,flush=True)
        if len(both)==2:
            break
