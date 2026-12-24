from itertools import combinations
from flint import fmpz_poly as Poly
from math import prod
t=Poly([0,1])
v=[[Poly([int(i==j)]) for j in range(3)] for i in range(3)]
for i in range(2,25):
    k=t+i
    v.append([(2*k+1)*v[i][j]+(2*k-k*k)*v[i-1][j]-k*(k-1)*v[i-2][j] for j in range(3)])
def det(u,v,w):
    return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3]) for i in range(3))
minors={}
for i,j,k in combinations(range(26),3):
    h=det(v[i],v[j],v[k])
    assert h.degree()==j+k-3 and h[h.degree()]==(-1)**i*(k-j)
    minors[i,j,k]=h
count=0
for a,b,c in combinations(range(1,26),3):
    S=(0,a,b,c)
    h=Poly([])
    for i,s in enumerate(S):
        R=tuple(r for r in S if r!=s)
        h+=(-1)**(i+s)*minors[R]*prod(t+r+1 for r in R)
    assert h.degree()==b+c-3 and abs(h[h.degree()])==a*(c-b),(a,b,c,h)
    count+=1
print(len(minors),count)
