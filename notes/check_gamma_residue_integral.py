from math import comb,lcm
from sympy import factorint
from flint import fmpz_mat
from fractions import Fraction as Q
from check_gamma_residue_closure import check


def trial(d,S,A,skew=0,limit=None):
    n=limit or d+1
    L=lcm(*range(1,n+1))
    H=[0]
    for i in range(1,n+1):
        H.append(H[-1]+L//i)
    R=lcm(*[comb(d,j) for j in range(d+1)])
    def row(P,part):
        value=sum((i*H[i]-L//2)*v for i,v in P.items())
        B=[sum(v*comb(d+1-i,j) for i,v in P.items()) for j in range(1,d)]
        weights=[R//comb(d,j) for j in range(1,d)]
        target=[0 if j==1 else (part*R*(skew+1)//(j+skew)) for j in range(1,d)]
        if limit:
            weights=[w*j*j for j,w in enumerate(weights,1)]
            target=[int(part*R*(0 if j==1 else Q(8*S, d)*(1+sum(Q(1,k) for k in range(1,d+1))-Q(5772,10000)) if j==2 else skew)) for j in range(1,d)]
        return [(value-A*L*part)*R*10**18,P.get(1,0)*R*10**18,sum(P.values())*R*10**18,part*R*10**8]+[x*w+y for x,w,y in zip(B,weights,target)]
    polys=[{1:S}]
    for i in range(2,n+1):
        pp=[p**k for p,k in factorint(i).items()]
        if len(pp)>1:
            c={1:i*(len(pp)-1),i:1}
            for p in pp:
                c[p]=-i//p
            polys.append(c)
    B,T=fmpz_mat([row(P,int(i==0)) for i,P in enumerate(polys)]).lll(transform=True,delta=0.99)
    for b,t in zip(B.tolist(),T.tolist()):
        if any(b[:3]) or abs(t[0])!=1:
            continue
        P={i:int(t[0]*sum(u*p.get(i,0) for u,p in zip(t,polys))) for i in range(1,n+1)}
        P={i:u for i,u in P.items() if u}
        z=[-sum(v*comb(d+1-i,j) for i,v in P.items()) for j in range(d+1)]
        if limit and min(z)<0:
            print('negative',[(j,round(z[j]/comb(d,j),7)) for j in range(2,d) if z[j]<0][:6], flush=True)
        if min(z)>=0:
            assert z[0]==z[d]==0 and z[1]==S and check(P,S)==-A
            return sum(Q(c,comb(d,j)) for j,c in enumerate(z))/(12*(d+1)), P


if __name__=='__main__':
    for d,S,A in [(20,12,7),(84,142,82)]:
        t=trial(d,S,A)
        assert t is not None
        print(d,S,A,t[0],max(abs(e) for e in t[1].values()))
