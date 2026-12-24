"""Exact primitive tensor rows and Gauss reduction, no gamma input."""
from math import comb, factorial, gcd, log
from fractions import Fraction as Q
from itertools import combinations

def cols(n,a):
    h=[Q(0)]
    for i in range(1,n+1):
        h.append(h[-1]+Q(1,i))
    X=[0]*a
    Y=[0]*a
    for j in range(n+1):
        l=n-j
        w=comb(n,j)**a*factorial(j)
        d=w*(a*(h[n]-h[l])+(a-1)*h[j])
        assert d.denominator==1
        for b in range(a):
            X[b]+=w*l**b
            Y[b]+=int(d)*l**b+(b*l**(b-1)*w if b else 0)
    assert primitive(X,Y)
    return X,Y

def primitive(S,T):
    return gcd(*(S[i]*T[j]-T[i]*S[j] for i,j in combinations(range(len(S)),2)))==1
def gram(n,weighted=False):
    X,Y=cols(n,3)
    U,V=cols(n,4)
    S=[i*j for i in X for j in U]
    T=[4*i*j-3*u*v for i,u in zip(Y,X) for j,v in zip(U,V)]
    assert primitive(S,T)
    if weighted:
        def root(r):
            z=1
            while (z+1)**r<=n**(r-1):
                z+=1
            return z
        d,e=root(3),root(4)
        scales=[d**(2-i)*e**(3-j) for i in range(3) for j in range(4)]
        S=[z*w for z,w in zip(S,scales)]
        T=[z*w for z,w in zip(T,scales)]
    return sum(x*x for x in S),sum(x*y for x,y in zip(S,T)),sum(y*y for y in T)
def reducegram(a,b,c):
    def norm(p,q):
        return a*p*p+2*b*p*q+c*q*q
    A,B,C=a,b,c
    v,w=(1,0),(0,1)
    while True:
        if C<A:
            A,C=C,A
            v,w=w,v
        if 2*abs(B)<=A:
            break
        t=(2*B+A)//(2*A)
        C+=t*t*A-2*t*B
        B-=t*A
        w=tuple(x-t*y for x,y in zip(w,v))
    assert A==norm(*v) and C==norm(*w)
    assert A*C-B*B==a*c-b*b and abs(v[0]*w[1]-w[0]*v[1])==1
    return A,abs(v[1])
if __name__=="__main__":
    for n in list(range(1,101))+[150,200,300,500,750,1000]:
        a,b,c=gram(n)
        M,q=reducegram(a,b,c)
        if n in (10,20,50,100,150,200,300,500,750,1000):
            print(n,round((log(a*c-b*b)/2-log(a))/n**(2/3),6),
                    round((log(M)-log(a))/2/n**(2/3),6),q.bit_length())
