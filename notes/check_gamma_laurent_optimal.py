from collections import defaultdict
from flint import fmpq as Q, fmpq_mat as Mat, arb, ctx
from math import comb,lcm,gcd
from sympy import factorint,primerange

def v(x,p):
    if not x:
        return 10**9
    ans=0
    for n,s in ((int(x.numerator),1),(int(x.denominator),-1)):
        while n%p==0:
            n//=p
            ans+=s
    return ans

def local(N,d,p):
    # Greedy p-adic elimination, using only columns in the given interval.
    u=(N-1).bit_length()
    m=2**u
    pairs=[(2,1)]
    if p and p<=20*d:
        pairs+=[(r,2**(r.bit_length()-1)) for r in primerange(3,min(20*d,2*d+4)+1)]
    columns=[]
    keys=[]
    J=[j for j in range(-d,d+1) if j]
    for a,b in pairs:
        lo=(N+b-1)//b
        choices=set(range(lo,lo+2*d+1))
        if p:
            t=p
            while t<=16*N//a:
                r=(lo+t-1)//t
                choices.update(x*t for x in range(r,r+3*d+1))
                t*=p
        for x in sorted(choices):
            if x>lo and x*a<=16*N:
                keys.append((a,b,x))
                columns.append([(Q(a)**j-Q(b)**j)*(Q(x)**j-Q(lo)**j) for j in J])
    rhs=[-Q(m)**j+u*(Q(2*N)**j-Q(N)**j) for j in J]
    original=columns
    chosen=[]
    for i in range(2*d):
        k=min(range(len(columns)),key=lambda t:v(columns[t][i],p)) if p else i
        pivot=columns[k]
        assert pivot[i]
        chosen.append(k)
        columns=[[z-y*w[i]/pivot[i] for y,z in zip(pivot,w)] for w in columns]
    sol=Mat([original[k] for k in chosen]).transpose().solve(Mat([[x] for x in rhs]))
    out=defaultdict(Q)
    out[2,1,N]=-u
    for i,k in enumerate(chosen):
        a,b,x=keys[k]
        out[a,b,x]+=sol[i,0]
        out[a,b,(N+b-1)//b]-=sol[i,0]
    assert not p or all(v(y,p)>=0 for y in out.values()),p
    return out

def clear(N,d):
    weights=local(N,d,0)
    b=lcm(*(int(y.denominator) for y in weights.values()))
    w={i:int(b*y) for i,y in weights.items()}
    for p in factorint(b):
        if b%p:
            continue
        x=local(N,d,p)
        c=lcm(*(int(y.denominator) for y in x.values()))
        g=gcd(b,c)
        a=pow(b//g,-1,c//g)
        t=(g-a*b)//c
        w={i:a*w.get(i,0)+t*int(c*x[i]) for i in w.keys()|x.keys()}
        b=g
    assert b==1
    return w
def construct(N,d,sign,w):
    z=defaultdict(Q,{k:Q(y) for k,y in w.items()})
    u=(N-1).bit_length()
    m=2**u
    nodes=[N+(N//(5*d))*i for i in range(5*d+1)]
    J=range(-4*d,d+1)
    g=Mat([[Q(x,N)**j for x in nodes] for j in J])
    rhs=Mat([[Q(-u) if j==0 else (sign*int(j==-d-2)-Q(m,N)**j)/(Q(2)**j-1)] for j in J])
    real=g.solve(rhs)
    out=defaultdict(Q)
    out[m]=1
    for i,x in enumerate(nodes):
        y=real[i,0]
        z[2,1,x]-=y
        out[2*x]+=y
        out[x]-=y
    blocks=set(k[:2] for k in z)
    D=2*d+1
    for a,b in blocks-{(2,1)}:
        terms={x:y for (i,k,x),y in z.items() if (i,k)==(a,b) and y}
        lo=(N+b-1)//b
        pts=range(lo,lo+D)
        J=range(-d,d+1)
        vals=Mat([[sum(y*Q(x)**j for x,y in terms.items())/(Q(2)**j-1) if j else Q(0)] for j in J])
        s=Mat([[Q(x)**j for x in pts] for j in J]).solve(vals)
        for i,x in enumerate(pts):
            t=s[i,0]
            z[a,b,2*x]-=t
            z[a,b,x]+=t
            z[2,1,a*x]+=t
            z[2,1,b*x]-=t
    for a,b in blocks:
        terms={x:y/Q(x)**d for (i,k,x),y in z.items() if (i,k)==(a,b) and y}
        if not terms:
            continue
        state=[Q(0)]*D
        for x in range(min(terms),max(terms)+1):
            y=terms.get(x,Q(0))
            for j in range(D):
                y+=state[j]
                y-=int((y+Q(1,2)).floor())
                state[j]=y
            if x>max(terms)-D:
                assert not y
            if y:
                for j in range(D+1):
                    t=y*((-1)**j*comb(D,j)*(x+j)**d)
                    out[a*(x+j)]+=t
                    out[b*(x+j)]-=t
    assert all(Q(y).denominator==1 for y in out.values())
    return {x:int(y) for x,y in out.items() if y}

def check(d,N):
    w=clear(N,d)
    ctx.prec=512
    for sign in (1,-1):
        out=construct(N,d,sign,w)
        assert min(out)>=N and max(out)<=16*N and sum(out.values())==1
        for j in range(1,d+1):
            assert not sum(y*x**j for x,y in out.items())
            assert not sum(Q(y,x**j) for x,y in out.items())
        V=defaultdict(int)
        for x,y in out.items():
            for p,e in factorint(x).items():
                V[p]+=e*y
        assert not any(V.values())
        A=Q(0)
        total=1
        for i in range(min(out),max(out)+1):
            A+=Q(total,i)
            total-=out.get(i,0)
        A+=Q.harmonic(min(out)-1)
        err=arb.const_euler()-arb(A)
        lead=sign*arb.bernoulli(d+2)/((d+2)*N**(d+2))
        assert err/lead>0
        print(d,N,sign,len(out),int(A.denominator).bit_length(),float(err),float(err/lead),flush=True)
if __name__=='__main__':
    for d in (2,4,6,8):
        check(d,max(d**4,32))
