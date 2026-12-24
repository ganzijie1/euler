from verify_gamma_bernoulli_inverse import inverse,Q,vp
from sympy import primerange
from math import prod
from collections import Counter


def test(m,a,l):
    nodes=list(range(2*m,2*m+l+1))
    co=[prod(Q(n*n,n*n-j*j) for n in nodes if n!=j) for j in nodes]
    assert all(sum(v*j**(2*k) for j,v in zip(nodes,co))==int(k==0) for k in range(l+1))
    s=Q(0)
    for n,v in zip(nodes,co):
        t=sum(Q(1,j) for j in range(1,n+1))-Q(1,2*n)
        u=Q(1,n*n-1)
        for k in range(1,m+1):
            t+=(-1)**(k-1)*a[k]*u
            u*=Q(2*k*(2*k+1),n*n-(k+1)**2)
        s+=v*t
    c=Counter()
    for p in primerange(3,m):
        k,r=divmod(m,p)
        if k>l or 4*r+2*l>=p or r<=l or k+r>=(p-1)//2 or 3*m+l>=p*p:
            continue
        diff=2*k+1+vp(s.p,p)-vp(s.q,p)
        assert diff>0
        c[k,diff]+=1
    return c


if __name__=='__main__':
    a=inverse(500)
    for l in [1,2,4,8]:
        print(l,sum((test(m,a,l) for m in range(100,501,10)),Counter()),flush=True)
