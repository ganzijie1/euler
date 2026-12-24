import sympy as sp
from flint import fmpz_mat
from math import lcm,gcd
from random import Random

def check(B,n,data,left,right):
    b=sp.Rational(B+1,B)
    def col(j):
        return [1,j]+[b**(k*j) for k in range(1,n+1)]
    v=sp.Matrix([1,0]+data)
    G=sp.Matrix([col(j) for j in range(n+2)]).T.inv()*v
    R=lcm(*(int(x.q) for x in G))
    while gcd(R,B*(B+1))>1:
        R//=gcd(R,B*(B+1))
    for prime_base,start,step in [(B+1,-left,1),(B,right,-1)]:
        block=sp.Matrix([col(start+step*j) for j in range(n+2)]).T
        d=lcm(*(int(x.q) for x in block.inv()*v))
        while (g:=gcd(d,prime_base))>1:
            R*=g
            d//=g
    cols=sp.Matrix([col(j) for j in range(-left,right+1)]).T
    rows=[]
    rhs=[]
    for i in range(n+2):
        mul=lcm(int(v[i].q),*(int(x.q) for x in cols.row(i)))
        rows.append([int(x*mul) for x in cols.row(i)])
        rhs.append(int(v[i]*mul))
    hnf=fmpz_mat(rows).transpose().hnf().tolist()[:n+2]
    solution=sp.Matrix(hnf).T.inv()*sp.Matrix(rhs)
    assert R==lcm(*(int(x.q) for x in solution)), (B,n,data,R, lcm(*(int(x.q) for x in solution)))

rng=Random(13)
count=0
for B in range(2,10):
    for n in range(2,7):
        for t in range(3):
            data=[sp.Rational(rng.randrange(1,100),rng.randrange(1,70)) for i in range(n)]
            for left,right in [(16,16),(10,10),(n+1,0),(1,n)]:
                check(B,n,data,left,right)
                count+=1
print(count)
