from math import comb
from fractions import Fraction as Q
from collections import defaultdict
from sympy import factorint


def eg(a,b):
    if not b:
        return a,1,0
    g,x,y=eg(b,a%b)
    return g,y,x-a//b*y


def compress(P,l,limit,start):
    if limit-start<l-1:
        return P
    step=(limit-start)//(l-1)
    nodes=[start+i*step for i in range(l)]
    # Exact Lagrange evaluation followed by rounding in the shifted-power kernel.
    vals=defaultdict(Q)
    for j,v in P.items():
        if not v:
            continue
        if j in nodes:
            vals[j]+=v
            continue
        prod=v
        for x in nodes:
            prod*=j-x
        den=step**(l-1)
        for i in range(1,l):
            den*=-i
        for i,x in enumerate(nodes):
            vals[x]+=Q(prod,(j-x)*den)
            if i+1<l:
                den=-den*(i+1)//(l-i-1)
    # Round the highest nonintegral coefficient by subtracting a multiple of
    # (t-1)^l. Each multiplier is at most 1/2 in absolute value.
    base=[(-1)**(l-i)*comb(l,i) for i in range(l+1)]
    for x in range(limit,start+l-1,-1):
        frac=vals[x]-round(vals[x])
        if frac:
            for i,v in enumerate(base):
                vals[x-l+i]-=v*frac
    assert all(v.denominator==1 for v in vals.values())
    return {i:int(v) for i,v in vals.items() if v}


def lift(R,l,compact=True,start=1):
    G=defaultdict(int)
    for j,v in R.items():
        if j<start:
            G[start*j]+=v
            G[start]-=v
        else:
            G[j]+=v
    mass=sum(G.values())
    G[start**2]+=mass
    G[start]-=2*mass
    P=defaultdict(int)
    for k in range(1,l):
        c=sum(v*comb(i,k) for i,v in G.items())
        if c==0:
            continue
        g=0
        seq=[]
        for b in range(2,k+2):
            g,x,y=eg(g,b**k-1)
            seq=[(u,v*x) for u,v in seq]+[(b,y)]
            if g==1:
                break
        assert g==1
        for b,v in seq:
            if compact and b!=2:
                v=(v*c)%(2**k-1)
            else:
                v*=c
            if compact and b==2:
                continue
            for i in range(k+1):
                a=v*comb(k,i)*(-1)**(k-i)
                G[i+start]+=a
                G[b*(i+start)]-=a
        if compact:
            rem=sum(v*comb(i,k) for i,v in G.items())
            assert rem%(2**k-1)==0
            for i in range(k+1):
                a=rem//(2**k-1)*comb(k,i)*(-1)**(k-i)
                P[i+start]+=a
                G[i+start]+=a
                G[2*(i+start)]-=a
    if compact and P:
        R2=compress(P,l,max((l+start-1)**2,max(R))//2,start)
        for poly,sgn in [(P,-1),(R2,1)]:
            for i,v in poly.items():
                G[i]+=v*sgn
                G[2*i]-=v*sgn
    assert all(sum(v*comb(i,k) for i,v in G.items())==0 for k in range(l))
    return {i:v for i,v in G.items() if v}


def run(h,compact=True,shift=0):
    F=defaultdict(int)
    residual=defaultdict(int)
    groups=defaultdict(lambda:defaultdict(int))
    for i in range(h+1):
        u=(-1)**i*comb(h,i)
        F[i+shift,shift]=u
        if not i:
            continue
        num=u
        for p,a in factorint(i).items():
            d=p**a
            v=(u*pow(i//d,-1,d))%d
            num-=v*(i//d)
            for j in range(1,i+1):
                groups[d][j+shift]+=v
        assert num%i==0
        for j in range(1,i+1):
            residual[j+shift]+=num//i

    def add(d,G):
        q=defaultdict(int)
        for i,v in G.items():
            for j in range(1,i):
                q[j*d-1]+=v
        lost=defaultdict(int)
        q={j:v for j,v in q.items() if v}
        assert all(j>=shift for j in q)
        for k in range(h-1):
            c=sum(v*comb(i-shift,k) for i,v in q.items())
            assert c%d==0 and (d>1 or c==0)
            if c:
                for j in range(k+1):
                    b=c*(-1)**(k-j)*comb(k,j)
                    lost[j]+=b//d
        if compact and lost:
            lost=compress(lost,h-1,h*h//2,0)
        q=defaultdict(int,q)
        for j,v in lost.items():
            j+=shift
            q[j]-=v*d
            residual[d+j+1]+=v
            residual[j+1]-=v
        for i,v in q.items():
            F[i+d,i]+=v
            F[i+d+1,i+1]-=v

    for d,R in groups.items():
        a=next(iter(factorint(d).values()))
        add(d,lift(R,(h-2)//d+a+1,compact,shift//d+1))
    add(1,lift(residual,h,compact,shift+1))
    F={k:v for k,v in F.items() if v}
    M=max(i for i,j in F)
    assert all(i>=j for i,j in F)
    assert {(i,j):v for (i,j),v in F.items() if i==j}=={(shift,shift):1}
    assert all(j>=shift for i,j in F)
    # In (x,t=xy), the off-diagonal layers are indexed by i-j.
    for k in range(h):
        H=defaultdict(int)
        for (i,j),v in F.items():
            H[i-j]+=v*comb(j,k)
        assert all(sum(v*comb(d,l) for d,v in H.items())==0 for l in range(h-k))
    diff=defaultdict(Q)
    for (i,j),v in F.items():
        if i>j:
            diff[j+1]-=Q(v,i-j)
            diff[i+1]+=Q(v,i-j)
    W=Q(0)
    weights=[]
    vals=defaultdict(Q)
    for j in range(1,M+1):
        W+=diff[j]
        weights.append(W)
        if W:
            for p,a in factorint(j).items():
                vals[p]+=a*W
    assert not any(vals.values())
    assert sum(weights)==1
    if shift:
        return F,weights
    print(h,M,len(F),max(abs(v).bit_length() for v in F.values()),flush=True)
    return M


if __name__=='__main__':
    for h in (8,12,16,20,24,28,32,40,48):
        assert run(h)<=h*h or h<24
