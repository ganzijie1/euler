from math import comb,lcm
from fractions import Fraction as Q
from sympy import factorint
from flint import fmpz_mat
from itertools import product
from check_gamma_residue_closure import check


def find(N,extra=0):
    d=N-1+extra
    D=lcm(*range(1,N+1))
    H=0
    atoms=[]
    for i in range(1,N+1):
        H+=D//i
        A=i*H-D//2
        atoms.append(A)
    scale=lcm(*[comb(d,j) for j in range(d+1)])
    def row(c,a):
        r=[sum(w*comb(d-i+1,j-i+1) for i,w in c.items() if i<=j+1)*(scale//comb(d,j)) for j in range(d+1)]
        return [10**10*scale*(sum(w*atoms[i-1] for i,w in c.items())-D*a),10**10*scale*sum(c.values())]+r
    rows=[row({},1),row({1:1},0)]
    for i in range(2,N+1):
        parts=[p**k for p,k in factorint(i).items()]
        if len(parts)<2:
            continue
        c={i:1,1:i*(len(parts)-1)}
        for p in parts:
            c[p]=-i//p
        rows.append(row(c,0))
    reduced=fmpz_mat(rows).lll(delta=0.99).tolist()
    best=None
    reduced=[list(map(int,row)) for row in reduced if not row[0] and not row[1]]
    def candidates():
        yield from reduced
        short=reduced[:7]
        for z in product(range(-1,2),repeat=len(short)):
            yield [sum(k*w for k,w in zip(z,cols)) for cols in zip(*short)]
    for line in candidates():
        if line[0] or line[1]:
            continue
        W=[int(x) for x in line[2:]]
        signs=[x>0 for x in W if x]
        if not signs or sum(x!=y for x,y in zip(signs,signs[1:]))!=1:
            continue
        if not signs[0]:
            W=[-x for x in W]
        if sum(W)>0:
            continue
        bound=Q(sum(abs(x) for x in W),12*scale*(d+1))
        if best and bound>=best[0]:
            continue
        P={}
        for j in range(d+1):
            v=sum((-1)**(j-k)*comb(j,k)*W[k] for k in range(j+1))*comb(d,j)
            assert v%scale==0
            if v:
                P[j+1]=v//scale
        s=sum(i*c for i,c in P.items())
        A=-check(P,s)
        assert A.denominator==1 and sum(P.values())==0 and s>0
        best=bound,s,int(A),P
    return best


if __name__=='__main__':
    for N in [12,16,20,24,32,40,50,64]:
        best=find(N)
        if best:
            print(N,float(best[0]),best[1:3],best[3] if N<=24 else '')
