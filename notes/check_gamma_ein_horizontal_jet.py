from flint import fmpz_mat,fmpq
from math import factorial,lcm
from sympy import factorint,primerange

def predicted(n,p):
    a=n//p
    def H(k):
        return sum(pow(i,-1,p) for i in range(1,k+1))
    for h in range((2*a+2)//3,a+1):
        R=(H(h)+2*H(a-h))%p
        s=3*h-2*a
        if s==0 and R!=0 or s==1 and (h*R-1)%p==0:
            continue
        return h
    return a+1

def index(rows):
    h=fmpz_mat(rows).hnf()
    v=1
    for j in range(h.ncols()):
        v*=int(h[j,j])
    return v

def minimum(n,r):
    L=lcm(*range(1,n+1))
    f=factorial(n)*L**(r-1)
    rows=[[0]*i+[f]+[0]*(n-i) for i in range(n+1)]
    seq=[[fmpq(1)]+[fmpq(0)]*(r-1)]
    for k in range(1,n+1):
        v=[]
        for j in range(r):
            v.append((seq[-1][j]-(v[-1] if j else 0))/k)
        seq.append(v)
    for j in range(r):
        t=[int(f*s[j]) for s in seq]
        for k in range(n+1):
            rows.append(t[k::-1]+[0]*(n-k))
    a=index(rows)
    b=index(rows+[[1]+[0]*n])
    c=b*f//a
    assert c==1 or c%minimum.prev==0
    minimum.prev=c
    assert c*L**(r-1)%factorial(r*(n//(r+1)))==0
    return c

if __name__=="__main__":
    for r in [2,3,4]:
        minimum.prev=1
        old=1
        for n in range(1,26):
            c=minimum(n,r)
            if r==2:
                for p in primerange(3,n+1):
                    if p*p>n:
                        assert factorint(c).get(p,0)==predicted(n,p),(n,p)
            print(r,n,factorint(c//old))
            old=c
