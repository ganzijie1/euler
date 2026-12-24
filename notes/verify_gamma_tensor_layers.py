"""Rational checks of one-step shape moves and the recurrence at the two endpoints."""
from fractions import Fraction as F
from math import comb,factorial,prod,gcd,lcm
def check(k,d):
    n=1<<k
    def col(N,Z):
        return [F((-1)**j*comb(d,j)*factorial(j-1)*prod(comb(x+j-1,j) for x in N),prod(comb(x-1,j) for x in Z)) for j in range(1,d+1)]
    N,Z=[n]*(k-1),[2*n]*k
    base=col(N,Z)
    def move(A,B,i,up):
        C=A if up else B
        m=C[i]
        old=col(A,B)
        C[i]+=1
        new=col(A,B)
        for j,(u,v) in enumerate(zip(old,new),1):
            assert m*v==(m+j if up else m-j)*u
        return new
    p=N.copy()
    for i in range(k-1):
        top=move(p,Z,i,True)
    q=Z.copy()
    for i in range(k):
        bot=move(N,q,i,False)
    assert bot[0]==F(-d,n*n)
    for j in range(1,d):
        assert n*n*bot[j]==-j*(d-j)*top[j-1]
    vals=[bot[0],base[0]]
    for _ in range(d+1):
        for i in [0,1]:
            vals.append(move(N,Z,i,False)[0])
    l=lcm(*(t.denominator for t in vals))
    g=gcd(*(int(t*l) for t in vals))
    assert l%(g*lcm(*range(1,d+1)))==0
    print(k,d,len(vals),g)
if __name__=='__main__':
    for k in [4,6,8,10,12,14]:
        check(k,2**(k//3)+1)

