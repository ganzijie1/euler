from gamma_gregorylarge_data import data
from flint import fmpz_poly as Poly


def shifted(c):
    l=next(j for j,a in enumerate(c) if a)
    r=max(j for j,a in enumerate(c) if a)
    return [(-1)**j*c[j] for j in range(l,r+1)]

def witness(v,m):
    x=Poly([0,1])
    d=len(v)-1
    n=d+m
    u=Poly([v[0]])
    f=Poly([1])
    for j in range(1,d+1):
        f*=x-j+1
        u=u*(n-x-d+j)+f*v[j]
    assert u(0)>0 and u(n)>0
    def find(a,b):
        if u(a)<0:return a
        if u(b)<0:return b
        if b-a<2:return None
        w=u(Poly([a,b-a]))
        rev=Poly([int(w[d-i]) for i in range(d+1)])
        if all(t>=0 for t in rev(x+1).coeffs()):return None
        m=(a+b)//2
        k=find(a,m)
        return k if k is not None else find(m,b)
    return find(0,n)

if __name__=='__main__':
    for c in data:
        v=shifted(c)
        a,b=0,1
        while witness(v,b) is not None:
            a,b=b,2*b
        while b>a+1:
            mid=(a+b)//2
            if witness(v,mid) is None:b=mid
            else:a=mid
        k=witness(v,a)
        assert k is not None and witness(v,b) is None
        from math import comb
        assert sum(x*comb(a,k-i) for i,x in enumerate(v) if 0<=k-i<=a)<0
        print(len(c),b,k,flush=True)
