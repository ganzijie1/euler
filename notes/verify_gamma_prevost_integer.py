from fractions import Fraction as F
from math import gcd,comb,lcm
from flint import fmpq_mat,fmpq

def solve(M,b):
    def q(x):return fmpq(x.numerator,x.denominator)
    z=fmpq_mat([[q(t) for t in row] for row in M]).solve(fmpq_mat([[q(t)] for t in b]))
    return [F(int(x.numerator),int(x.denominator)) for x in z.entries()]

def construct(K,r,S,A):
    k=(K-1).bit_length()
    b=2**k
    H=[F(0)]
    for i in range(1,12*K): H.append(H[-1]+F(1,i))
    I=list(range(K,6*K))
    d={i:2*i*(2*i+1) for i in I}
    h=lambda i:H[i-1]-H[2*i-1]
    J=[K+i*(K//r) for i in range(r+1)]
    c=solve([[F(K,i)**j for i in J] for j in range(r+1)],
            [k*S]+[-S*F(K,b)**j/(1-F(1,2)**j) for j in range(1,r+1)])
    diff=A-S*H[b-1]-sum(x*h(i) for i,x in zip(J,c))
    a=dict(zip(J,c))
    target=A-S*H[b-1]-k*S*h(b)
    a[b]=a.get(b,0)-k*S
    assert sum(a.values())==0
    acc=0
    t={}
    for i in I:
        acc+=a.get(i,0)
        t[i]=-acc/d[i]
    t[K]+=diff
    assert sum(t.values())==target
    D=lcm(*d.values())
    rem=target*D
    assert rem.denominator==1
    rem=int(rem)
    base={}
    L=[1]
    for i in I:L.append(lcm(L[-1],d[i]))
    for i in reversed(I):
        old=L[i-K]
        g=gcd(old,d[i])
        m=d[i]//g
        u=(rem//(D//(old*m))*pow(old//g,-1,m))%m
        if u>m//2:u-=m
        base[i]=u
        rem-=u*(D//d[i])
    assert rem%D==0
    base[K]+=d[K]*(rem//D)
    for i in I:t[i]-=F(base[i],d[i])
    M=[sum(t[i]*comb(i,j) for i in I) for j in range(r)]
    assert M[0]==0
    J=[K+i*(K//(2*r-1)) for i in range(2*r)]
    w=solve([[comb(i,j) for i in J] for j in range(r)]+[[F(1,i)**j for i in J] for j in range(1,r+1)],[x-round(x) for x in M]+[0]*r)
    for i,x in zip(J,w):t[i]-=x
    u=solve([[comb(i,j) for i in range(K,K+r)] for j in range(r)],[round(x) for x in M])
    ans={i:F(base[i],d[i]) for i in I}
    for i,x in enumerate(u,K):
        assert x.denominator==1
        ans[i]+=x
        t[i]-=x
    for i in range(K,6*K-r):
        z=t[i]
        for j in range(r+1):
            v=(-1)**j*comb(r,j)
            ans[i+j]+=round(z)*v
            t[i+j]-=z*v
    assert not any(t.values())
    out=[0]*(12*K+1)
    def shift(i,c):
        out[i]+=c
        out[2*i]-=c
    out[b]=S
    shift(b,k*S)
    for i,z in ans.items():
        v=z*d[i]
        assert v.denominator==1
        shift(i,-int(v))
        shift(i+1,int(v))
    assert sum(out)==S and sum(v*H[i-1] for i,v in enumerate(out) if v)==A
    for p in range(2,len(out)):
        if any(p%j==0 for j in range(2,p)): continue
        q=p
        total=0
        while q<len(out):
            total+=sum(out[q::q])
            q*=p
        assert total==0
    print(K,r,S,A,max(map(abs,out)).bit_length(),flush=True)
    return out

if __name__=='__main__':
    for K,r in [(16,3),(32,5),(64,8),(128,12)]:
        for S,A in [(1,0),(0,1),(71,41),(-26,-15)]:construct(K,r,S,A)

