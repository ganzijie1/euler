from flint import fmpq, fmpq_poly as Poly
from check_gamma_gregory_fixedthird import series
from sympy import primerange
from math import factorial


def red(q,p):
    return int(q.p%p)*pow(int(q.q%p),-1,p)%p


def verify(nmax,c):
    A=Poly([fmpq(1,i+1) for i in range(nmax+1)])
    C=Poly(c)(Poly([1,-1]))
    Q=series(C,A,nmax+1)
    S=[fmpq(0)]
    for j in range(1,nmax+1):
        S.append(S[-1]+Q[j]/j)
    inv=series(Poly([1]),A,100)
    B=[(C*inv).truncate(100)]
    for _ in range(100):
        B.append((B[-1]*inv).truncate(100))
    counts=[0]*4
    for p in primerange(3,100):
        for j in range(nmax+1):
            H,l=divmod(j,p-1)
            assert red(Q[j]*(-p)**H,p)==red(B[H%p][l],p)
            counts[0]+=1
        for n in range(p,nmax+1):
            k,a=divmod(n,p)
            u,t=divmod(k,p-1)
            H=p*u+t
            M=sum(v*b**t for b,v in enumerate(c,1))
            if k*M%p==0 or any((k-i)%p**i==0 for i in range(1,k) if p**i<=k):
                continue
            D=(-1)**t*M*pow(factorial(t),-1,p)
            R=-D*pow(k,-1,p)
            r=a+t-p+1
            if r>=0:
                R+=sum(red(B[t+1][i],p)*pow(i-t-1,-1,p) for i in range(r+1))
            assert R%p==red(S[n]*(-p)**(H+1),p),(n,p,c)
            counts[1 if r<0 else 2 if R%p else 3]+=1
    print(c,counts,flush=True)


if __name__=='__main__':
    for row in ([1],[0,2,0,-1],[-1,1],[1,-2,1],[-9,20,0,-10]):
        verify(500,row)
