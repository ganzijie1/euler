from fractions import Fraction as Q
from math import comb
from verify_gamma_sondow_shortshift import reduce


def verify(n,m,gap):
    b=reduce(n,m,True,gap)
    assert b and b[0]==1 and not any(b[1:gap])
    h=[Q(0)]
    for j in range(1,m+1):
        h.append(h[-1]+Q(1,j))
    r=sum(x*sum(comb(n,i)**2*h[s+i] for i in range(n+1)) for s,x in enumerate(b))
    assert r.denominator==1
    tail=sum(Q(abs(x),(n*comb(s+n,n))**2) for s,x in enumerate(b) if s)
    low=1/(2*(n+1)**2*h[n+1])
    assert tail<low/2 and sum(b)
    print(n,m,sum(b),int(r),float(tail/low),flush=True)


if __name__=="__main__":
    for n in range(6,21):
        verify(n,7*n,n)
