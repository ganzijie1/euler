from flint import fmpq as Q
from itertools import product


def farey(x,J):
    a,b=int(x.floor()),1
    c,d=a+1,1
    while b+d<=J:
        if x*(b+d)>=a+c:
            a,b=a+c,b+d
        else:
            c,d=a+c,b+d
    assert a*d+1==b*c and a<=x*b and x*d<c
    return b,d


def complete(B):
    b,d=B
    a=(-pow(d,-1,b))%b
    return a,(1+a*d)//b


def solve(U,V):
    b,d=U
    e,f=V
    a,c=complete(U)
    g,h=complete(V)
    X=(-f*b,-f*d,e*b,e*d)
    Y=(h*b-2*f*a,h*d-2*f*c,2*e*a-g*b,2*e*c-g*d)
    def candidate(p,q):
        N=tuple(x*p+y*q for x,y in zip(X,Y))
        return max(map(abs,N)),q,N
    best=candidate(0,1)
    q=1
    while q<=best[0]:
        L=best[0]-1
        if L<0:
            break
        hi=min((L-y*q*(1 if x>0 else -1))//abs(x) for x,y in zip(X,Y))
        lo=max(-((L+y*q*(1 if x>0 else -1))//abs(x)) for x,y in zip(X,Y))
        for p in range(lo,hi+1):
            best=min(best,candidate(p,q))
        q+=1
    M,q,(i,j,k,l)=best
    assert i*l-j*k==2*q*q and (e*i+f*k,e*j+f*l)==(q*b,q*d)
    return best


def harmonic(j):
    return Q.harmonic(j)-Q(1,2*j)


if __name__=='__main__':
    for k in range(1,11):
        J=2**k
        u=2*harmonic(J)-harmonic(J*J)
        v=harmonic(2*J)-harmonic(J)
        U,V=farey(u+v,J),farey(u+2*v,J)
        M,q,N=solve(U,V)
        if M<=12:
            for i,j,s,t in product(range(1-M,M),repeat=4):
                x,y=V[0]*i+V[1]*s,V[0]*j+V[1]*t
                assert x<=0 or x*U[1]!=y*U[0] or (i*t-j*s)*U[0]**2!=2*x*x
        print(J,U,V,M,q,N,flush=True)
