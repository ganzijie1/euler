from math import comb,factorial
from fractions import Fraction as F
from collections import defaultdict
from sympy import factorint,primerange


def smooth(h):
    d=4**h
    v=defaultdict(int)
    rem=factorial(d)
    for r in range(2*d):
        u=0
        while 2**u*3**r<d:
            u+=1
        m=2**u*3**r
        s=rem*pow(2**(u*d),-1,3**d)%3**d if u else rem
        x=6**d*m**d*s
        v[m]+=(1+h+u+r)*x
        v[2*m]-=(h+u)*x
        v[3*m]-=r*x
        rem=(rem-s*2**(u*d))//(3**d)
        if not u:
            break
    assert rem==0
    z=(4*d*100)**d
    v[d]+=z
    v[2*d]-=2*z
    v[4*d]+=z
    mass=6**d*factorial(d)
    assert sum(v.values())==mass
    for p,target in ((2,-h*mass),(3,0)):
        assert sum(x*factorint(n).get(p,0) for n,x in v.items())==target
    assert all(x%n**d==0 for n,x in v.items())
    assert sum(F(x,n**(d+2)) for n,x in v.items())>0
    if h>2:
        return
    a=500*d
    w=defaultdict(int)
    t={a+i:6**d*(a+i)**d*(-1)**i*comb(d,i) for i in range(d+1)}
    for n,x in t.items():
        for j,y in v.items():
            w[d*n*j]+=2*x*y
        for j,y in t.items():
            w[d*n*j]-=x*y
    assert sum(w.values())==mass**2
    for r in range(1,d+1):
        assert not sum(F(x,n**r) for n,x in w.items())
    logs=defaultdict(int)
    for n,x in w.items():
        for p,e in factorint(n).items():
            logs[p]+=x*e
    assert not any(logs.values())


def local(d,p):
    b=(p**3+2*d-1)//(2*d)
    assert b%p
    assert d*d<=3*(b-d-1)<4*b<2*d*d
    w={m*d*(b-j):sign*(-1)**j*comb(d+1,j)*(12*(b-j))**d
        for m,sign in ((3,-1),(4,1)) for j in range(d+2)}
    assert all(v%p**3 for v in w)
    assert sum(x*sum(pow(k,-1,p) for k in range(1,n//p**3+1)) for n,x in w.items())%p==pow(12*b,d,p)*pow(2,-1,p)%p
    return 1


if __name__=='__main__':
    for h in range(1,6):
        smooth(h)
    print('5 smooth grids, 2 products and',sum(local(d,p) for d in range(100,401,2) for p in primerange(92*d//100+1,(95*d+99)//100)),'prime tests')
