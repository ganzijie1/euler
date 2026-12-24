"""Exact harmonic sums for two adjacent shifts. Tests signs only at sample parameters."""
from math import lcm, gcd
from fractions import Fraction
from verify_gamma_cheb_filter import multiply

def samples():
    f=[1]
    for poly,n in [([0,1,-1],360),([1,-4,4],74),([1,-5,5],66)]:
        for _ in range(n):
            f=multiply(f,poly)
    for p,k in [(3,7),(7,4),(13,3),(2003,1),(2011,1)]:
        P=p**k
        B=(P+1)//2
        L=lcm(*range(1,P+4))
        H=[0]
        for n in range(1,P+4):
            H.append(H[-1]+L//n)
        for d in [2,8,16,32,64,128,256]:
            v=[]
            for j in (0,1):
                A=sum(c*i**d*(H[2*i]-H[i]) for i,c in enumerate(f,B-1000+j))
                v.append(A)
            assert v[0]%p!=0
            if abs(v[0])*2>=abs(v[1]):
                out=v[0]
            else:
                out=(P+2)*(v[1] if v[1]%p else sum(v))
            assert abs(out)*2>=max(map(abs,v))
            assert out%p!=0
            odd=L//gcd(L,out)
            while not odd%2:
                odd//=2
            assert lcm(*range(1,P+1))%odd==0
            assert v[0]%p == f[-1]*pow(B,d,p)*(L//P)%p
            yield P,d,tuple((n>0)-(n<0) for n in v), Fraction(out,L)

if __name__=='__main__':
    from collections import Counter
    cases=list(samples())
    print(len(cases),Counter(s for P,d,s,a in cases))
