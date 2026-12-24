from fractions import Fraction as F
from math import gcd, lcm, comb, ceil


def D(i):
    return (2*i+1)*(2*i+2)


def particular(a,d,delta):
    L=lcm(*(D(i) for i in range(a,d+1)))
    y=delta*L
    assert y.denominator==1
    z=int(y)
    g=L
    old=[]
    for i in range(a,d+1):
        old.append(g)
        g=gcd(g,L//D(i))
    assert g==1
    v=[0]*(d+1)
    for i in range(d,a,-1):
        b=L//D(i)
        t=old[i-a]
        g=gcd(b,t)
        v[i]=(z//g*pow(b//g,-1,t//g))%(t//g)
        z-=b*v[i]
    v[a]=z//(L//D(a))
    assert sum(F(v[i],D(i)) for i in range(a,d+1))==delta
    return v


def run(a,j,l,B):
    d=8*a-1
    r=a.bit_length()-1
    H=[F(0)]
    for i in range(1,16*a+1):
        H.append(H[-1]+F(1,i))
    base=B*(H[a]+r*(H[a]-H[2*a]))
    T=ceil(base)
    delta=T-base
    v=particular(a,d,delta)
    S=[-F(c,D(i)) for i,c in enumerate(v)]
    S[a]+=delta
    g=gcd(D(j),D(l))
    t=sum(i*x for i,x in enumerate(S))*g/(j-l)
    S[j]-=t/g
    S[l]+=t/g
    v[j]+=ceil(t)*(D(j)//g)
    v[l]-=ceil(t)*(D(l)//g)
    assert sum(S)==sum(i*x for i,x in enumerate(S))==0
    for i in range(a,d-1):
        c=S[i]
        for h in range(d-i+1):
            z=(-1)**h*comb(d-i,h)
            S[i+h]-=c*z
            v[i+h]+=ceil(c)*z*D(i+h)
    assert not any(S)
    Q=[0]*(d+2)
    Q[a]=B*r
    for i in range(a,d+1):
        Q[i]+=v[i]
        Q[i+1]-=v[i]
    assert sum(Q)==B*r and all(type(c)==int for c in Q)
    P=[0]*(16*a+1)
    P[a]=B
    for i,c in enumerate(Q):
        P[i]+=c
        P[2*i]-=c
    assert sum(P)==B and sum(c*h for c,h in zip(P,H))==T
    assert not any(P[:a])
    coeff=[sum(P[i]*comb(16*a-i,k-i) for i in range(a,k+1)) for k in range(a,16*a+1)]
    assert min(coeff)>0
    print(a,j,l,B,T,len(str(max(map(abs,P)))))


if __name__=='__main__':
    for a,j,l in [(2,2,4),(4,13,17),(8,13,17),(16,22,34),(32,71,175)]:
        run(a,j,l,10000)

