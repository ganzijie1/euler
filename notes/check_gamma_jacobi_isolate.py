"""Exact checks of single-prime corrections with a specified prime cutoff."""
from math import comb, lcm, gcd
from fractions import Fraction as Q
from sympy import primerange
from check_gamma_jacobi_roots import weights

def run(N,J,d,cut):
    ps=list(map(int,primerange(2,N+d+2)))
    hs=[Q(0)]
    for k in range(1,N+d+1):
        hs.append(hs[-1]+Q(1,k))
    def block(n,sign):
        j=J if (-1)**(J-d)==sign else J-1
        nodes=range(n+1-j,n+2)
        roots=[s for s in nodes if any(s%p==0 for p in ps if p>cut)]
        assert len(roots)<=d,(N,n,len(roots),d)
        roots+= [s for s in nodes if s not in roots][:d-len(roots)]
        u=weights(n,j,roots)
        assert all(sign*(-1)**(j-r)*x>=0 for r,x in enumerate(u))
        assert sum(u)>0
        for s in roots:
            i=n+1-s
            assert not sum(x*comb(j-r,i)*comb(n+j-r-i,j-r) for r,x in enumerate(u))
        return sum(u),sum(x*(hs[n]+hs[j-r]) for r,x in enumerate(u))
    S,A=block(N,1)
    D=1
    for p in ps:
        if p<=J:
            power=p
            while power*p<=N+d:
                power*=p
            D*=power
    cnt=0
    for p in ps:
        if not J<p<=N:
            continue
        t=N//p*p
        sl,al=block(t-1,-1)
        sr,ar=block(t+d,1)
        B=lcm(sl,sr)
        diff=(ar*(B//sr)-al*(B//sl))*D
        assert diff.denominator==p
        ap=D*A*p
        val=(-ap.numerator*pow(ap.denominator*diff.numerator,-1,p))%p
        A+=val*diff/D
        cnt+=1
    assert (D*A).denominator==1
    print(N,J,d,cut,cnt,(S*D).bit_length(),flush=True)

if __name__=="__main__":
    run(257,30,10,230)
    run(1024,64,14,850)
    run(2048,98,18,1600)

