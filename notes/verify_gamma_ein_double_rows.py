from verify_gamma_ein_double_hasse import calc
from flint import fmpq_poly, fmpq
from sympy import primerange
from math import factorial, comb
from verify_gamma_ein_double import values, mul

def vp(a,p):
    assert a
    v=0
    while a%p==0:
        v+=1
        a//=p
    return v

def rows(d,N):
    w=fmpq_poly([0]+[fmpq((-1)**(i-1),i) for i in range(1,N+1)])
    f=calc(d,N)
    if d==3:
        w=4*f-3*calc(4,N)-2*w
    total=0
    for p in primerange(d+1,30):
        for s in range(10):
            for n in range(0,N+1,p):
                a=n//p
                u=min(s,a)
                v,r=divmod(a-u,d)
                t=u-int(u>0 and r==d-1)
                q=(a-t)//d
                idx=p*(t+d*q)
                if idx==0: continue
                P=fmpq_poly([1])
                for g in [w]*t+[f]*q:
                    P=(P*g).truncate(idx+1)
                assert vp(int(P[idx].q),p)==u+2*v+(t!=u),(d,p,s,n)
                total+=1
    return total

def powers(d,N):
    X=values(d,N)
    Y=[1]+[0]*N
    total=0
    for t in range(1,5):
        Y=mul(X,Y)
        r=t*d
        for p in primerange(r+1,N//r+1):
            v=sum((-1)**(r-j)*comb(r,j)*Y[j*p+r-j] for j in range(r+1))
            assert vp(v,p)==(d-2)*t
            total+=1
    return total
if __name__=='__main__':
    print('powers',sum(powers(d,240) for d in range(3,8)),flush=True)
    print('rows',sum(rows(d,65) for d in range(3,8)))
