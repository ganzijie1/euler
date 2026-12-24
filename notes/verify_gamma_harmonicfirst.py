from verify_gamma_harmonicflat import solve
from math import comb,lcm,isqrt
from fractions import Fraction as F
from sympy import nextprime,factorint


def run(M,B,T):
    p=int(nextprime(isqrt(M)))
    s=p-2
    w=[0]*(M+1)
    w[1]=B
    def add(j,g,h,c):
        for i in range(h+1):
            b=(-1)**(i+h)*comb(h,i)*c
            w[j+i]+=b
            w[g*(j+i)]-=b
    for h in range(1,s+1):
        v=solve([1-g**h for g in range(2,min(h+1,M//(h+1))+1)],-sum(comb(j,h)*c for j,c in enumerate(w)))
        for g,c in enumerate(v,2):
            add(1,g,h,c)
    L=lcm(*range(1,M+1))
    H=[0]
    for j in range(1,M+1):
        H.append(H[-1]+L//j)
    t=[L//((2*j+1)*(2*j+2)) for j in range(1,M//2)]
    for _ in range(s):
        t=[x-y for x,y in zip(t,t[1:])]
    v=solve(t,L*T-sum(c*h for c,h in zip(w,H)))
    for j,c in enumerate(v,1):
        add(j,2,s+1,(-1)**(s+1)*c)
    assert sum(c*h for c,h in zip(w,H))==L*T
    assert all(sum(j**i*c for j,c in enumerate(w))==0 for i in range(1,s+1))
    assert sum(w)==B
    log={}
    for j,c in enumerate(w):
        if c:
            for l,h in factorint(j).items():
                log[l]=log.get(l,0)+h*c
    assert not any(log.values())
    mod=p**(p-1)
    val=0
    blocks=[0]
    for i in range(1,3*M*p+1):
        if i%p:
            val=(val+pow(i,-1,mod))%mod
        else:
            blocks.append(val)
    for b in (1,2,3):
        assert (sum(c*blocks[b*j] for j,c in enumerate(w))+B*pow(b,p-1,mod)*p**s)%mod==0
    return w


if __name__=='__main__':
    for M in (16,24,26,48,50,120,122,168,170,288,290,360,362,528,530):
        for B,T in [(1,1),(19,11)]:
            run(M,B,T)
        print(M,'ok')

