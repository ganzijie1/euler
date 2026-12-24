from verify_gamma_cm_gregoryterminal import data,lcm,gcd
from sympy import factorint,primerange
from math import comb
from collections import Counter

def run(p):
    T,D,_=data(p)
    w=1
    while w*8<p:w*=2
    def mass():
        h=w.bit_length()-1
        return Counter({w:h+1,2*w:-h})
    def project(a):
        out=Counter({a:1})
        out.subtract(mass())
        for q,v in factorint(a).items():
            i=0
            while q<<i<p/8:i+=1
            out[q<<i]-=v
            out[2*w]+=i*v
            out[w]-=i*v
            for j,c in mass().items():out[j]+=v*c
        return out
    G=[project(a) for a in range((p+31)//32,15*p//16+1)]
    b1=2*round((p/48-1)/2)+1
    b2=2*round((8*p/25-1)/2)+1
    W=Counter()
    for b,t,v in [(b1,1,1),(b1,2,-1),(b2,3,1),(b2,2,-1)]:
        for i in range(3):
            W[t*(b+i)]+=(-1)**i*comb(2,i)*v
    assert p/64<=b1<=p/32 and 3*b2>=15*p/16 and 3*(b2+2)<=63*p/64
    K=p*p
    den=D[0]
    V=[0]+[sum((-1)**j*comb(a-1,j)*int(den*T[j]) for j in range(a)) for a in range(1,p+1)]
    def S(B):return sum(V[i]*c for i,c in B.items())
    def norm(B):return sum(map(abs,B.values()))
    H=[S(B) for B in G]
    for L in (0,1,-p):
        A=1+abs(L)*norm(mass())+K*sum(map(norm,G))
        B=Counter({i:c*A for i,c in W.items()})
        for i,c in mass().items():B[i]+=c*L
        s=S(B)
        g=gcd(den,s,*H)
        F=den//g
        jobs=[[] for v in H]
        for q in primerange(2,p+1):
            if F%q:continue
            I=[i for i,y in enumerate(H) if (y//g)%q]
            if I:jobs[I[-1]].append(q)
            else:assert (s//g)%q
        for Y,v,Q in zip(G,H,jobs):
            x=next(z for z in range(K+1) if all(((s+z*v)//g)%q for q in Q))
            s+=v*x
            for i,c in Y.items():B[i]+=c*x
        assert s==S(B) and gcd(s,den)==g and sum(B.values())==L
        values=Counter()
        for i,c in B.items():
            for q,z in factorint(i).items():values[q]+=z*c
        assert not any(values.values())
        B.subtract({i:c*A for i,c in W.items()})
        assert norm(B)<A
        assert all(b1<=i<=3*b2 for i,c in B.items() if c)
        print(p,L,F.bit_length(),flush=True)
if __name__=='__main__':
    for p in (503,601,701):
        run(p)
