"""Small exact tests of derivative allocation over a finite field."""
from math import factorial
from flint import nmod_mat
P=1000003

def test(s,m,k):
    x=2**k
    pairs=[(i,j) for j in range(s+1) for i in range(2*s-2*j+1)]
    d=len(pairs)
    L=(d-s)*m
    C=[[0]*d for _ in pairs]
    for idx,(i,j) in enumerate(pairs):
        if j:
            for offset,f in enumerate((1,-k-1,k)):
                C[idx][pairs.index((i+offset,j-1))]=j*f
    jet=[[int(j==0) for i,j in pairs]]
    # (l-C) y_l = -diag(i) y_(l-1)
    for l in range(1,L):
        y=[]
        for t,(i,j) in enumerate(pairs):
            y.append((sum(a*b for a,b in zip(C[t],y))-i*jet[-1][t])*pow(l,-1,P)%P)
        jet.append(y)
    eq=nmod_mat([[jet[l-a][t] if l>=a else 0
                  for a in range(m+1) for t in range(d)] for l in range(L)],P)
    B,num=eq.nullspace()
    assert num>=s*m+d
    # Artificial common zero forces additional derivatives at the evaluation point.
    for z in (0,2):
        rows=[]
        for h in range(num):
            co=[[int(B[a*d+t,h]) for t in range(d)] for a in range(m+1)]
            for _ in range(z):
                co=[[((co[a-1][t] if a else 0)-x*(co[a][t] if a<len(co) else 0))%P
                      for t in range(d)] for a in range(len(co)+1)]
            rows.append(co)
        vals=[]
        rank=total=0
        for order in range(d+z):
            for co in rows:
                vals.append([sum(c[t]*pow(x,a,P) for a,c in enumerate(co))%P for t in range(d)])
            r=nmod_mat(vals,P).rank()
            total+=(r-rank)*order
            rank=r
            if rank==d:
                break
            new=[]
            for co in rows:
                seq=[]
                for a,c in enumerate(co+[[0]*d]):
                    seq.append([(a*c[t]+sum(c[b]*C[b][t] for b in range(d))
                                -(i*co[a-1][t] if a else 0))%P for t,(i,j) in enumerate(pairs)])
                new.append(seq)
            rows=new
        assert rank==d and z*d<=total<=s*m+2*d*d+z*d
        print(s,m,k,num,z,rank,total)

for s in (2,3,4):
    test(s,6,5)

