"""Exercise the exact congruences on finite dyadic forests."""
from math import gcd, lcm, isqrt
from flint import fmpq as F


def verify(k,S,v=0,root=None,fraction=1,sparse=False):
    N=2**k*3**v
    T=N//2
    B=(k+1)*S
    U=lambda n: sum(F(1,i) for i in range(1,n+1))-F(1,2*n)
    blocks=[]
    if v:
        B=20*N
        a=(k+1)*S-B
        assert a>=0
        for p,q,c in [(256,243,2*a+3*v*S),(9,8,5*a+8*v*S)]:
            stride=2*N//p
            blocks.append((q*stride,p*stride,c))
    initial=S*U(2*N)-B*(U(2*N)-U(N))
    for l,h,c in blocks:
        initial-=c*(U(h)-U(l))
    A=int(initial.floor())
    r=initial-A
    R=isqrt(int(400/r))
    if R*R*r<400:
        R+=1
    if root is not None:
        R=root
    def d(n):
        return 4*n*(n+1)*(2*n+1)
    J=int((d(R)*r).ceil())
    J=int(J*fraction)
    D=1
    mod={}
    def add(n):
        nonlocal D
        if n in mod:
            return
        inc=d(n)//gcd(D,d(n))
        assert n==R or inc<=5*n
        D*=inc
        mod[n]=inc
        if n<T:
            add(2*n)
            add(2*n+1)
    add(R)
    initial_tree=set(mod)
    L=1<<((T//(R+1)).bit_length()-1)
    stages=[]
    while L<T//8:
        step=1<<((T//L).bit_length()-1)
        width=(2*L+step-1)//step
        assert width<=L//2
        # Only affects the choice of a block. Projection checks below are exact.
        def score(n):
            if n in mod:
                return 0
            return (2*n+1)/gcd(D,2*n+1)/n**3+(score(2*n)+score(2*n+1) if n<T else 0)
        sums=[0]
        for i in range(L//2,L):
            sums.append(sums[-1]+score(i))
        i=min(range(len(sums)-width),key=lambda j:sums[j+width]-sums[j])
        stages.append((L,width))
        for n in range(i+L//2,i+L//2+width):
            add(n)
        L*=2
    for n in range(L//2,L):
        add(n)
    assert all(n in mod for n in range(T,2*T))
    scaled=r*D
    assert scaled.q==1
    z=int(scaled.p)
    lower={}
    for n in sorted(mod):
        a=n//2
        lower[n]=lower[a]+mod[a]-int(sparse) if a in mod and a!=R else (J if n in initial_tree else 0)
    coeff={}
    for n,m in reversed(mod.items()):
        if n==R:
            assert D==d(R)
            coeff[n]=z
            break
        h=D//d(n)
        t=lower[n]+(z*pow(h,-1,m)-lower[n])%m
        coeff[n]=t
        assert (z-t*h)%m==0
        z=(z-t*h)//m
        D//=m
    assert 0<coeff[R]<=J,(R,J,coeff[R],stages)
    W=[0]*N+[B]*N+[S]
    for l,h,c in blocks:
        for n in range(l,h):
            W[n]+=c
    for n,t in coeff.items():
        W[n]+=t
        W[2*n]-=t
        W[2*n+1]-=t
    assert min(W)>=0 and W[-1]==S
    w=[x-y for x,y in zip(W,[0]+W)]
    assert sum(w)==S
    if sparse:
        active=sum(m>1 for m in mod.values())
        jumps=sum(x!=0 for x in w)
        assert jumps<=12*active+12
        print("M, S, A, active, support",2*N,S,A,active,jumps)
    check=S*U(2*N)-sum(a*F(2*n+1,2*n*(n+1)) for n,a in enumerate(W[1:-1],1))
    assert check==A
    for n in range(2*N,1,-1):
        if w[n]:
            fac=next((j for j in range(2,isqrt(n)+1) if n%j==0),None)
            assert fac
            w[fac]+=w[n]
            w[n//fac]+=w[n]
    if root is None:
        print(k,S,A,R,stages,len(mod),coeff[R],J,flush=True)
    return W,A


if __name__=="__main__":
    verify(13,16000)
    verify(14,24000)
    verify(12,30000,1)

