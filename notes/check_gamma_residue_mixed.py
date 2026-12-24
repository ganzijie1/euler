from fractions import Fraction as Q
from math import lcm
from sympy import primerange


def test(M):
    N=(M+1)**2
    K=N//2
    H=[Q(0)]
    L=[1]
    for j in range(1,N+2):
        H.append(H[-1]+Q(1,j))
        L.append(lcm(L[-1],j))
    def f(n):
        return n*H[n]-Q(1,2)
    U=2*(f(M+1)-f(M))-f(M*M)+2*f(M*(M+1))-f(N)
    V=[None]+[2-2*(H[2*i]-H[i])-Q(1,2*i+1) for i in range(1,K+1)]
    G=[1]*(K+1)
    radix=[1]*(K+1)
    for j in range(2,K+1):
        assert V[j-1]-V[j]==Q(1,j*(2*j-1)*(2*j+1))
        G[j]=lcm(G[j-1],(V[1]-V[j]).denominator)
        assert G[j]==L[2*j+1]//2
        radix[j]=G[j]//G[j-1]
    R=1+sum(radix[3:])
    target=Q(int(N*U)+2,N)
    assert 1<N*(target-U)<=2
    D=V[1]-U
    T=100*N*R
    Y=T*(V[1]-target)
    A=2*int((Y/D-2*R)/2)
    assert A>0
    z=G[K]*(Y-A*D)
    assert z.denominator==1
    z=int(z)
    counts=[0]*(K+1)
    for j in range(K,2,-1):
        if radix[j]==1:
            continue
        v=G[j]*(V[1]-V[j])
        assert v.denominator==1
        counts[j]=z*pow(int(v),-1,radix[j])%radix[j]
        z-=counts[j]*int(v)
        assert z%radix[j]==0
        z//=radix[j]
    counts[2]=z
    counts[1]=T-A-sum(counts)
    assert min(counts)>=0
    assert A*U+sum(counts[i]*V[i] for i in range(1,K+1) if counts[i])==T*target
    tail=[0]*(K+2)
    for i in range(K,0,-1):
        tail[i]=tail[i+1]+counts[i]
    prev=T*2
    tested=0
    for p in primerange(3*N//5+1,4*N//5+1):
        if p*5>=4*N or target.denominator%p==0:
            continue
        s=(p-1)//2
        X=A+counts[s]+2*tail[s+1]
        assert X%p==0 and X<=prev
        prev=X
        tested+=1
    print(M,target,T,T-A,tested)


if __name__=='__main__':
    for m in (16,24,32,48,64):
        test(m)
