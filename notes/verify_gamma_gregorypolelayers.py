from fractions import Fraction as F
from math import comb

def vp(x,p):
    if not x: return 10**6
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k

def val(x,p):
    return vp(x.numerator,p)-vp(x.denominator,p)

def test(p,a,N=55):
    q=p**a
    base=[F(1)]
    greg=[F(1)]
    for j in range(1,N):
        base.append(-sum(F((-1)**k*comb(q,k+1),q)*base[j-k] for k in range(1,min(j+1,q))))
        greg.append(-sum(greg[j-k]/(k+1) for k in range(1,j+1)))
    hit=0
    for r in range(N):
        gap=F(0)
        height=0
        for j in range(1,N):
            height=max(height,(j+q-1)//(q*(p-1))+vp(j,p))
            g=sum((-1)**k*comb(r,k)*greg[j-k] for k in range(min(r,j)+1))
            u=sum((-1)**k*comb(r%q,k)*base[j-k] for k in range(min(r%q,j)+1))
            gap+=(g-u)/j
            value=val(gap,p)
            assert value>=a-height,(r,j,p,a,value,height)
            hit+=int(value==a-height)
    return N*(N-1),hit

if __name__=='__main__':
    print(tuple(map(sum,zip(*(test(p,a) for p in (2,3,5,7) for a in (1,2,3))))))
