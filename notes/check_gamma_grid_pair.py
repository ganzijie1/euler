"""Compute the two scaled sums from every binomial coefficient modulo p^2."""
from math import comb


def split(x,p):
    v=0
    while x%p == 0:
        v+=1
        x//=p
    return v,x


def scaled(p,k,a,r):
    m=p**k
    n=a*m+r
    mod=p*p
    # Work with p times B_r, without grouping by the offsets.
    regular=[]
    extra=[]
    unit=1
    order=0
    for i in range(n,0,-1):
        if order < 2 and i%p:
            w=(-1 if (n-i)%2 else 1)*unit*pow(i,2*n,mod)%mod
            if order:
                extra.append((i,p*w%mod))
            else:
                regular.append((i,w))
        va,x=split(n+i,p)
        vb,y=split(n-i+1,p)
        order+=va-vb
        unit=unit*x*pow(y,-1,mod)%mod
    h=[0]
    for j in range(1,n*n//(m*m)+1):
        term=pow(j//p,-1,mod) if j%p==0 else p*pow(j,-1,mod)
        h.append((h[-1]+term)%mod)
    return sum(x*(sum(y*h[i*j//(m*m)] for j,y in regular)
                  +2*sum(y*h[i*j//(m*m)] for j,y in extra))
               for i,x in regular)%mod


def check(p,k,a):
    coeff=[(-1)**u*comb(2*a,a-u)*pow(u,-1,p)%p for u in range(1,a+1)]
    diag=sum(v*v for v in coeff)
    edge=sum(coeff[u-1]*coeff[2*u-1] for u in range(1,a//2+1))
    b=pow(2,2*(a*p**k+2),p*p)
    x,y=[scaled(p,k,a,r) for r in (1,2)]
    assert (y-(b-4)**2*x+8*p*b*(diag-edge))%(p*p)==0, (p,k,a)
    return int(x%p != 0)


if __name__ == "__main__":
    cases=[(p,2,a) for p in [17,29,37,53,61,73,89,97,107]
           for a in range(1,(p-9)//8+1)]
    cases += [(17,3,1),(29,3,2),(37,3,3),(17,4,1)]
    print(len(cases),"pairs,",sum(check(*t) for t in cases),"with a pole before subtraction")
