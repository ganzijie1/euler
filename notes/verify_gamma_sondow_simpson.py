from flint import nmod_mat
from math import lcm
from collections import defaultdict


def simpson(L,scales,top,n=21,p=1000003):
    pts=[(a,b,k) for a,k in scales for b in range(a*L)]
    d=lcm(*(a*k for a,k in scales))
    table=[]
    for a,b,k in pts:
        row=defaultdict(int)
        for v in range(k+1):
            u,y,c=(a,b,1) if v==k else (a*k,b*k+2*v,-1)
            for i,w in enumerate([1,4,1]):
                row[(y+i)*(d//u)] += c*w*(d//u)
        table.append(row)
    poles=sorted(set().union(*table))
    mat=[]
    for x in poles:
        row=[r.get(x,0) for r in table]
        mat.append([a*d for a in row]+[-a*x for a in row])
    A=nmod_mat(mat,p)
    N,k=A.nullspace()
    m=len(pts)
    X=nmod_mat([[(int(N[i,j])+n*int(N[i+m,j]))%p for j in range(k)] for i in range(m)],p)
    ker,h=X.transpose().nullspace()
    start=pts.index((top,0,2))
    bad=[]
    for pos in range(top*L-4):
        j=top*n+pos
        a=[j*(2*j+1),-(j+6)*(2*j+3),-j*(2*j+9),(j+6)*(2*j+11)]
        v=[x-y for x,y in zip(a+[0],[0]+a)]
        if any(sum(x*int(ker[start+pos+i,k]) for i,x in enumerate(v))%p for k in range(h)):
            bad.append(pos)
    print(top,L,len(pts),h,len(bad),bad[:18],flush=True)


if __name__=="__main__":
    for top in [1,2,3,4,6,8,12,15,24,30]:
        scales=[(a,k) for a in range(1,top+1) for k in range(2,2*top//a+1) if 2*top%(a*k)==0]
        simpson(6,scales,top)
