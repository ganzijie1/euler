from flint import fmpq as Q, arb, ctx
from math import prod


I=[27,28,30,33,35,39,40,42,45,50]
P=[15,0,0,14,35,0,-15,-35,1,-14]
U=[2,0,0,2,5,0,-2,-5,0,-2]
M=[0,-14,-44,0,37,14,-14,-23,43,0]
V=[0,-2,-6,0,5,2,-2,-3,6,0]


def verify(a):
    u=3**a
    N=105*u-1
    h=[Q(1)]
    for k in range(1,N+6):
        h.append(-sum(h[k-i]/(i+1) for i in range(1,k+1)))
    vals={}
    nodes={u*m for i in I for m in (i,105-i)}
    for m in range(1,max(nodes)+1):
        if m in nodes:
            partial=Q(0)
            for k in range(1,N+6):
                partial-=h[k]/k
                if k>=N:
                    vals[m,k]=partial
        h=[Q(1)]+[h[k]-h[k-1] for k in range(1,N+6)]
    ctx.prec=4*N+100
    for row,change,q in [(P,U,2),(M,V,-2)]:
        v={m*u:w+2*a*z for i,w,z in zip(I,row,change) for m in (i,105-i)}
        assert sum(v.values())==q
        assert prod(Q(m)**w for m,w in v.items())==1
        assert all(v[i*u]*(-1)**(i*u-1)>=0 for i in I)
        S=[sum(w*vals[m,k] for m,w in v.items()) for k in range(N,N+6)]
        assert S[0]==S[1]
        assert all(x<y for x,y in zip(S[1:],S[2:]))
        assert S[-1]<q*arb.const_euler()
        print(N,q,(q*arb.const_euler()-S[0]).str(8),len(str((S[0]/q).q)),flush=True)


if __name__=='__main__':
    for row,total,factor in [(P,1,1),(M,-1,1),(U,0,Q(1,3)),(V,0,3)]:
        assert sum(row)==total
        assert prod(Q(i*(105-i))**w for i,w in zip(I,row))==factor
    for a in [0,1]:
        verify(a)
