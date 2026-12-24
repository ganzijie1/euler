from check_gamma_mixed_residues import matrix
from flint import nmod_mat
from math import comb

L=60
M=[matrix(L,t) for t in (-1,0,1,2)]
def block(rows):
    a,b,c,d=rows
    return [6*b,-2*a-3*b+6*c-d,3*a-6*b+3*c,-a+3*b-3*c+d]
polys=[]
for rows in zip(*M):
    polys.append(sum(map(list,zip(*(block(col) for col in zip(*rows)))),[]))
for depth in (3,5,8):
    rows=[[0]*(L*j)+p+[0]*(L*(depth-3-j)) for j in range(depth-2) for p in polys]
    def rank(rs):
        return nmod_mat(rs,1000003).rank()
    r=rank(rows)
    for d in range(depth):
        rr=[]
        for v in range(1,L):
            row=[0]*(L*(depth+1))
            for j in range(d+1):
                c=(-1)**(d-j)*comb(d,j)
                row[L*j+v]+=L*c
                row[L*j]-=(L-v)*c
                row[L*(j+1)]-=v*c
            rr.append(row)
        e=rank(rows+rr)-r
        print(depth,d,r,e,flush=True)
        if not e:
            break
from flint import fmpz_mat
assert depth==8 and d==7 and r==374 and e==0
assert fmpz_mat(rows+rr).rank()==374
print("exact rank certified")
