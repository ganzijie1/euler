from fractions import Fraction as F
from sympy import primerange
from verify_gamma_bt_binetunit import v,mul


def interpolate(nodes,values):
    result={}
    for m in nodes:
        poly=[F(1)]
        for b in nodes:
            if b!=m:
                poly=mul(poly,1,-b*b)
        denom=sum(x/F(m)**(2*j) for j,x in enumerate(poly))
        result[m]=sum(x*y for x,y in zip(poly,values))/denom
    return result


def step(w,g,z):
    assert sum(z.values())==0
    for m,x in z.items():
        w[m]=w.get(m,0)-x
        w[m*g]=w.get(m*g,0)+x


def check(d,p):
    n=d+1
    N=(3*n*n+3)//4
    w={1:F(1)}
    l=min(d,max(0,p//2-1)) if p>2 else 0
    for j in range(1,l+1):
        g=next(k for k in range(2,j+2) if pow(k,2*j,p)!=1)
        step(w,g,interpolate(range(1,l+2),[F(k==j)/(1-F(g)**(-2*j)) for k in range(l+1)]))
    def moment(j):
        return sum(x/F(m)**(2*j) for m,x in w.items())
    if l<d:
        nodes=[]
        q=1
        a=(p+2)//3
        while q<=N:
            k=(p*q)//2-q//2 if p==2 else a if q==1 else a*(p-1)*(q//p)
            nodes.extend([q*i for i in range(1,N//q+1) if i%p][:k])
            q*=p
        assert len(nodes)>=n
        z=interpolate(nodes[:n],[0]+[moment(j)/(1-F(4)**(-j)) for j in range(1,n)])
        assert all(v(x,p)>=0 for x in z.values())
        step(w,2,z)
    assert max(w)<=2*N and sum(w.values())==1 and all(v(x,p)>=0 for x in w.values())
    assert all(moment(j)==0 for j in range(1,n))


if __name__=='__main__':
    count=0
    for d in range(1,21):
        for p in primerange(2,2*d+7):
            check(d,p)
            count+=1
    print(count)
