from flint import fmpz_mat
from fractions import Fraction as Q
from math import factorial, comb
import mpmath as mp
def odd(n):
    return n//(n&-n)
def dot(u,v):
    return sum(a*b for a,b in zip(u,v))
def close(rows,u):
    rows=[[int(x) for x in row] for row in fmpz_mat(rows).lll().tolist()]
    ort=[]
    for r in rows:
        t=list(map(Q,r))
        for w in ort:
            lam=dot(t,w)/dot(w,w)
            t=[x-lam*y for x,y in zip(t,w)]
        ort.append(t)
    for r,w in reversed(list(zip(rows,ort))):
        k=round(dot(u,w)/dot(w,w))
        u=[x-k*y for x,y in zip(u,r)]
    return u
def pair(b,M):
    P=[Q(0),Q(1)]
    R=[Q(1),Q(0)]
    for d in range(1,M):
        for t in (P,R):
            t.append((2+Q(b,d))*t[-1]-t[-2])
    return P,R
def solve(a,M,verbose=True):
    F=odd(factorial(M-1))
    A=odd(factorial(a))
    N=F*A
    L=1<<(M.bit_length()-1)
    T=16*L
    data=[]
    r=[16]
    u=[0]
    for b,c,h in [(4,1,3),(8,-2,-2),(16,1,0)]:
        P,R=pair(b,M)
        t=1
        alpha=0
        inv=pow(-b,-1,N)
        for j in range(1,M+a+1):
            t=t*j*inv%N
            alpha=(alpha+t)%N
        r.append(c*(16//b)*alpha%N)
        u.append(h*(16//b)*F*alpha%N-Q(h*16*F,b)*R[a]/P[a])
        data.append((b,c,h,P,R))
    err=close([r]+[[int(i==j)*N for j in range(4)] for i in range(1,4)],u)
    z=Q(err[0]*L,F)
    U=Q(0)
    H=[Q(0)]
    for i in range(1,M+1):
        H.append(H[-1]+Q(1,i))
    height=0
    sums=[]
    for i,(b,c,h,P,R) in enumerate(data,1):
        X=(c*z+h*T)/b
        Y=Q(err[i]*L,F)+Q(h*T,b)*R[a]/P[a]
        w=[0]*(M+1)
        x,y=X,Y
        for d in range(M,a+1,-1):
            m=odd(d-1)
            t=x*factorial(d-1)
            assert t.denominator==1
            w[d]=L*(int(t)*pow(L*b**(d-1),-1,m)%m)
            x-=w[d]*P[d]
            y-=w[d]*R[d]
        w[a]=P[a+1]*y-R[a+1]*x
        w[a+1]=R[a]*x-P[a]*y
        assert all(t.denominator==1 for t in w)
        w=list(map(int,w))
        residual=list(map(Q,w))
        residual[a]-=P[a+1]*Y-R[a+1]*X
        residual[a+1]-=R[a]*X-P[a]*Y
        for d in range(a+1,M):
            t=residual[d-1]/d
            residual[d-1]-=t*d
            residual[d]+=t*(2*d+b)
            residual[d+1]-=t*d
            k=round(t)
            w[d-1]-=k*d
            w[d]+=k*(2*d+b)
            w[d+1]-=k*d
        assert not any(residual)
        assert dot(w,P)==X and dot(w,R)==Y
        height=max(height,max(map(abs,w)))
        sums.append(X*b)
        Avals=[Q(1),Q(1-b)]
        for d in range(1,M):
            correction=Q(b**d*(d*d+(1-2*b)*d-b),factorial(d+1))
            Avals.append(((2*d+b)*Avals[-1]+correction)/d-Avals[-2])
        for d in [a,M]:
            assert Avals[d]==1+sum(Q(comb(d,j)*b**j,factorial(j-1))*(H[d-j]-2*H[j]+Q(1,j)) for j in range(1,d+1))
        U+=dot(w,Avals)
    assert sum(sums)==T and dot(sums,[2,3,4])==0
    mp.mp.dps=100
    E=mp.mpf(U.numerator)/U.denominator+mp.euler*T
    if verbose:
        print(a,M,T,height,U.denominator.bit_length(),mp.nstr(E,7))
    return U,T,height
if __name__=='__main__':
    for a in (4,8,12,20,32,48,64):
        solve(a,5*a+1)
