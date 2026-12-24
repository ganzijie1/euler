"""Test the chain seed over the rationals using interpolation."""
from math import comb, gcd, lcm, prod, factorial
from fractions import Fraction as Q
from collections import defaultdict
from sympy import factorint

def test(N,h,report=False):
    T=[N//4]
    while 3**(len(T)-1)<3*h:
        T.append(T[-1]*3//(4 if 3*T[-1]>=N else 2))
    M=[lcm(*range(t,t+h)) for t in T]
    assert all(p<=4*h for p in factorint(gcd(*M)))
    a=N//8
    m=h+h//2
    roots=[Q(-i) for i in range(h)]+[Q(-i)-Q(1,2) for i in range(h//2)]
    U=[]
    residues=[]
    for d,n in [(2,m),(3,2*h)]:
        row=defaultdict(Q)
        for j in range(n+1):
            t=a+j
            den=(-1)**(n-j)*factorial(j)*factorial(n-j)
            if d==2:
                ratio=prod(t-x for x in roots)/den
                b=[ratio*prod(-i-a-l for l in range(n+1) if j!=l)/
                   prod(-i-x for x in roots if x!=-i) for i in range(h)]
                r=[Q(0)]*(2*h)
                for i in reversed(range(1,h)):
                    r[i]=r[2*i]/2-b[i]
                r[0]=-2*b[0]
                residues.append(r[:h])
            else:
                ratio=Q(prod((t+i)*(3*t+i) for i in range(h)),3**h*den)
            row[d*t]+=ratio
            row[t]-=ratio
        U.append(row)
    for j,t in enumerate(T):
        b=(t//3**j).bit_length()-1
        assert t==3**j*2**b
        c=defaultdict(Q)
        c[t]=Q(1)
        for row,fac in zip(U,[b,j]):
            for s,u in row.items():
                c[s]-=fac*u
        for l,r in enumerate(residues):
            v=sum(x/(t+i) for i,x in enumerate(r))
            c[2*(a+l)]-=v
            c[a+l]+=v
        assert sum(c.values())==1
        log=defaultdict(Q)
        for s,v in c.items():
            for p,e in factorint(s).items():
                log[p]+=v*e
            q=(v*M[j]/comb(s+h-1,h)).denominator
            assert all(p<=10*h for p in factorint(q))
        assert not any(log.values())
        for i in range(h):
            assert sum(v/(s+i) for s,v in c.items())==0
        if report and j==0:
            import mpmath as mp
            mp.mp.dps=100+max(abs(v.numerator).bit_length() for v in c.values())//3
            A=mp.fsum(mp.harmonic(s-1)*v.numerator/v.denominator for s,v in c.items())
            print(N,h,mp.nstr(mp.euler-A,9))
    return len(T)

if __name__=="__main__":
    print(sum(test(2**k,h) for k in [11,13,16] for h in [2,3,6,11,15,24]),"exact chain checks passed")
