from math import comb,lcm,log
from sympy import primerange, factorint
from flint import fmpz_mat,fmpq,arb,ctx,nmod_mat


def rows(n,r):
    M=3*n+r
    L=lcm(*range(1,2*n+1))
    U=[0]*(3*n+1)
    for i in range(n+1):
        for j in range(n+1):
            U[n+i+j]+=(-1)**(i+j)*comb(n,i)*comb(n,j)*2**j
    C=sum(x*x for x in U)
    d=[0]*(3*n+2)
    for i in range(n,3*n+1):
        for k in range(i+1,3*n+1):
            a=-2*U[i]*U[k]*(L//(k-i))
            d[i+1]+=a
            d[k+1]-=a
    W=[]
    t=0
    for j in range(n+1,3*n+1):
        t+=d[j]
        W.append(t)
    assert sum(W)==C*L
    facts=[factorint(i) for i in range(1,M+1)]
    ps=list(primerange(2,M+1))
    V=[[sum(v*facts[n+h+j].get(p,0) for j,v in enumerate(W))
        for p in ps] for h in range(r+1)]
    return U,C,L,ps,V


def check(n,r):
    U,C,L,ps,V=rows(n,r)
    H=[fmpq(0)]
    for j in range(1,3*n+r+1):
        H.append(H[-1]+fmpq(1,j))
    D=lcm(*range(1,len(H)))
    ctx.prec=30*n+128
    last=None
    for h,row in enumerate(V):
        A=sum(u*u*H[h+i] for i,u in enumerate(U))
        assert (A*D).q==1
        I=C*arb.const_euler()-arb(A)+sum(t*arb(p).log() for p,t in zip(ps,row))/L
        assert I>0 and (last is None or I<last)
        last=I
    if nmod_mat([line[1:] for line in V],1000000007).rank()==r+1:
        print(n,r,len(ps),r+1,None,flush=True)
        return
    HNF=fmpz_mat([line[1:]+line[:1] for line in V]).hnf()
    g=next((abs(int(row[-1])) for row in HNF.tolist() if row[-1] and not any(row[:-1])),0)
    value=None if g==0 else round(log(g//(g&-g))/n,5)
    print(n,r,len(ps),HNF.rank(),value,flush=True)


if __name__=='__main__':
    for n in (6,12,24,48,72,96,120,180):
        check(n,n//3)
