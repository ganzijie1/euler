from fractions import Fraction as F
from math import comb
from gamma_gregorylarge_data import data

def ord2(a):
    return ((a&-a).bit_length()-1) if a else 10**9

def v(q):
    return ord2(q.numerator)-ord2(q.denominator)

def check(N):
    B=[F(1)]
    T=[F(0)]
    for j in range(1,N):
        B.append(-sum(B[j-k]/(k+1) for k in range(1,j+1)))
        T.append(T[-1]+F(1,j*2**j))
    count=0
    for a in range(N):
        q=[]
        s=F(0)
        h=0
        for j in range(1,N):
            q=sum((-1)**k*comb(a,k)*B[j-k] for k in range(min(j,a)+1))
            s+=q/j
            h=max(h,(j-1)//2+ord2(j))
            assert v(q-F((-1)**a,2**j))>=-((j-1)//2)
            assert v(s-(-1)**a*T[j])>=-h
            count+=1
    for c in data:
        n=len(c)-1
        h=max((j-1)//2+ord2(j) for j in range(1,n+1))
        mid=sum((-1)**i*x for i,x in enumerate(c))
        assert ord2(mid)>=-h-v(T[n])
        print(n+1,-h-v(T[n]),ord2(mid))
    print(count,'checked')

if __name__=='__main__':check(145)
