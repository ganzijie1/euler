"""Exact checks of the local dilation pivot. All moduli are small examples."""
from fractions import Fraction
from math import comb, factorial


def direct(p,j,L,T):
    P=p**j
    d=(P+L-1)//L
    h=[Fraction()]
    for i in range(1,L*d+1):
        h.append(h[-1]+Fraction(1,i))
    for i in range(1,L*d+1):
        h[i]-=Fraction(1,2*i)
    def f(n):
        return sum((-1)**(n-i)*comb(2*n,n-i)*i**(2*n)*
                   (h[d*i]-h[(d-1)*i]) for i in range(1,n+1))/(factorial(2*n)//2)
    z=P*(factorial(2*L)//2)*(f(L)-f(T))
    actual=z.numerator*pow(z.denominator,-1,p)%p
    expected=1+int((L-2)*d>P)
    assert actual==expected,(p,j,L,T,d,actual,expected)
    return expected


if __name__=='__main__':
    counts={1:0,2:0}
    for p in (5,7,11,13,17,19,23,29,31):
        for m in (p,p*p):
            for L in range(m+1,101,m):
                for j in range(2,6):
                    P=p**j
                    if not L<P<=3000:
                        continue
                    d=(P+L-1)//L
                    T=(P-1)//d
                    if L/d>=m-2:
                        continue
                    counts[direct(p,j,L,T)]+=1
    print(counts)
