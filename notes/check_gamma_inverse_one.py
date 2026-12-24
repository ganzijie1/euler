from collections import defaultdict
from fractions import Fraction as F
from math import comb, gcd, lcm
from sympy import factorint
from mpmath import mp


def inverse(nodes, target):
    # Solve sum y_x x^(-j) = target[j].
    assert len(nodes)==len(target)
    for x in nodes:
        poly=[F(1)]
        for y in nodes:
            if y!=x:
                poly=[F(x,x-y)*(q-y*r) for q,r in zip(poly+[0],[0]+poly)]
        yield x,sum(u*v for u,v in zip(poly,target))


def layered(start,p,d):
    if not p:
        return list(range(start,start+d+1))
    nodes=[]
    layer=1
    while len(nodes)<d+1:
        lo=(start+layer-1)//layer
        for i in range(lo,lo+p*layer):
            if i%p:
                nodes.append(i*layer)
                if len(nodes)==d+1:
                    return nodes
        layer*=p


def anchors(N):
    m=[]
    sign=[]
    r=0
    while True:
        u=0
        while 2**u*3**r<N:
            u+=1
        m.append(2**u*3**r)
        sign.append((3,2**(prev-u)) if r else (2,1))
        if r==0:
            m0=u
        prev=u
        if u==0:
            return m,sign,m0
        r+=1


def short_nodes(start,p,d,H):
    nodes=[]
    layer=1
    while True:
        lo=(start+layer-1)//layer
        size=2*H*p if layer==1 else H*p*layer
        for i in range(lo,lo+size):
            if i%p:
                nodes.append(i*layer)
                if len(nodes)==d+1:
                    return nodes
                if layer==1 and len(nodes)==H*p:
                    break
        layer*=p


def local(N,d,p):
    m,sign,u=anchors(N)
    pos=len(m)-1 if p==2 else 0
    target=defaultdict(lambda:[F()]*(d+1))
    target[2,1][0]=-u
    for r in range(1,pos+1):
        target[sign[r]][0]-=1
    layer=1
    while p and layer*p<=d+1:
        layer*=p
    H=(d+layer)//layer if N<d**3 else d+1
    for j in range(1,d+1):
        a=2
        if p and p<=d+2 and (p<=3*H or j>=3*H):
            a=p
        elif p:
            while pow(a,j,p)==pow(a-1,j,p):
                a+=1
        assert a<=d+2
        target[a,a-1][j]=-F(1,m[pos]**j)/(F(1,a**j)-F(1,(a-1)**j))
    z=defaultdict(F)
    for (a,b),t in target.items():
        start=(N+min(a,b)-1)//min(a,b)
        if p and p<=d+1 and p>3*H and a==p:
            nodes=short_nodes(start,p,d,H)
        else:
            nodes=layered(start,p,d)
        assert max(nodes)*max(a,b)<=16*N
        for x,q in inverse(nodes,t):
            assert not p or q.denominator%p
            z[a,b,x]+=q
    # Move the chosen point to the first anchor using adjacent identities.
    for r in range(1,pos+1):
        a,b=sign[r]
        z[a,b,m[r]//a]+=1
    return z


def clear(N,d):
    z=local(N,d,None)
    den=lcm(*(x.denominator for x in z.values()))
    u={k:int(v*den) for k,v in z.items()}
    for p in factorint(den):
        if den%p:
            continue
        local_z=local(N,d,p)
        b=lcm(*(x.denominator for x in local_z.values()))
        g=gcd(den,b)
        s=pow(den//g,-1,b//g)
        t=(g-s*den)//b
        u={k:s*u.get(k,0)+t*int(b*local_z[k]) for k in u.keys()|local_z.keys()}
        den=g
    assert den==1
    return u

def construct(N,d):
    z=defaultdict(F,{k:F(v) for k,v in clear(N,d).items()})
    # Comparison solution, determinant decomposition of the difference.
    m,_,u=anchors(N)
    rhs=[-u]+[-F(1,m[0]**j)/(F(1,2**j)-1) for j in range(1,d+1)]
    base=dict(inverse([N+i*(N//d) for i in range(d+1)],rhs))
    for x,y in base.items():
        z[2,1,x]-=y
    blocks={(a,b) for a,b,x in z}
    for a,b in blocks-{(2,1)}:
        terms=[(x,y) for (i,k,x),y in z.items() if (i,k)==(a,b)]
        targets=[sum(y/x**j for x,y in terms)/(F(1,2**j)-1) for j in range(1,d+1)]
        lo=(N+min(a,b)-1)//min(a,b)
        for x,t in inverse(range(lo,lo+d),targets):
            t*=x
            z[a,b,2*x]-=t
            z[a,b,x]+=t
            z[2,1,a*x]+=t
            z[2,1,b*x]-=t
    w=defaultdict(F,{m[0]:F(1)})
    for x,y in base.items():
        w[2*x]+=y
        w[x]-=y
    D=d+1
    for a,b in blocks:
        v={x:y for (i,k,x),y in z.items() if (i,k)==(a,b) and y}
        if not v:
            continue
        lo,hi=min(v),max(v)
        # Divide successive coefficients by (1-X)^D, retaining fractions.
        denom=lcm(*((y/x**d).denominator for x,y in v.items()))
        state=[0]*D
        for x in range(lo,hi+1):
            q=int(v.get(x,F())*denom/x**d)
            for j in range(D):
                state[j]=(state[j]+q)%denom
                q=state[j]
            if x>hi-D:
                assert q==0
            if q:
                t=F(q if 2*q<=denom else q-denom,denom)
                for j in range(D+1):
                    y=t*(-1)**j*comb(D,j)*(x+j)**d
                    w[a*(x+j)]+=y
                    w[b*(x+j)]-=y
    assert all(v.denominator==1 for v in w.values())
    return {x:int(v) for x,v in w.items() if v}


def check(d,N=None):
    if N is None:
        N=d**3
    w=construct(N,d)
    assert min(w)>=N and max(w)<=16*N and sum(w.values())==1
    for r in range(1,d+1):
        assert not sum(F(y,x**r) for x,y in w.items())
    logs=defaultdict(int)
    for x,y in w.items():
        for p,e in factorint(x).items():
            logs[p]+=y*e
    assert not any(logs.values())
    s=F()
    acc=F()
    for x in range(1,max(w)+1):
        s+=F(1,x)
        if x in w:
            acc+=w[x]*(s-F(1,2*x))
    mp.dps=120
    print(d,len(w),max(abs(y) for y in w.values()).bit_length(),mp.nstr(mp.euler-mp.mpf(acc.numerator)/acc.denominator,10),int(mp.log10(acc.denominator))+1,flush=True)


if __name__=='__main__':
    for d in (4,6,8,10,12):
        check(d)
