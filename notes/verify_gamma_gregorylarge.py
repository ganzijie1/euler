from fractions import Fraction as R
from math import comb,gcd
from sympy import Poly,Symbol,factorint
from flint import arb,ctx

def check(c):
    n=len(c)
    v={}
    for a,x in enumerate(c,1):
        for p,k in factorint(a).items():
            v[p]=v.get(p,0)+x*k
    assert not any(v.values())
    p=Poly.from_list(c[::-1],gens=Symbol('x'))
    assert p.eval(-1)>0
    assert not any(lo<0 and m%2 for (lo,hi),m in p.intervals(sup=0))
    u=[(-1)**j*sum(x*comb(i,j) for i,x in enumerate(c)) for j in range(n)]
    q=[]
    for j in range(n):
        q.append(u[j]-sum((q[i]*R(1,j-i+1) for i in range(j)),R(0)))
    S=sum(q[i]/i for i in range(1,n))
    assert S.denominator==1 and u[0] and u[-1]==0
    b=[sum(u[j]*comb(2*(n-2-j),n-2-j+i)*4**j for j in range(n-1)) for i in range(n-1)]
    err=R(2*sum(map(abs,b))-abs(b[0]),4**(n-2)*2*n)
    ctx.prec=7*n
    L=u[0]
    diff=arb.const_euler()*L+int(S)
    assert 0<diff<arb(err.numerator)/err.denominator
    print(n,L,int(S),gcd(L,int(S)),diff.str(9),float(err),next(j for j,x in enumerate(c) if x),p.degree(),flush=True)
if __name__=='__main__':
    from gamma_gregorylarge_data import data
    for c in data:
        check(c)
