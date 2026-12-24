"""Verify exact primitive Gram matrices including both q=d and q=2d."""
from math import gcd, isqrt
from sympy import divisors, mobius, totient
from flint import fmpz_mat


def check(d):
    terms = [(l,int(mobius(d//l)*totient(l))) for l in divisors(d)]
    def gram(i,j):
        return sum(w*(int((i-j)%l==0)-int((i+j)%l==0))
                   for l,w in terms)
    idx = [i for i in range(1,isqrt(d)+1) if gcd(i,d)==1]
    nodes = [(i,d) for i in idx]
    if d%2:
        nodes += [(i,2*d) for i in idx if i%2]
    def row(i,q):
        if q==2*d:
            return [(2*i,1),(i,-1)]
        return [(i*(1+d%2),1)]
    rows = [row(i,q) for i,q in nodes]
    matrix = fmpz_mat([[sum(u*v*gram(i,j) for i,u in x for j,v in y)
                        for x in rows] for y in rows])
    rank = matrix.rank()
    print(d,rank,len(rows))
    assert rank==len(rows)


if __name__=='__main__':
    for d in (127,225,315,512,675,945,1024,1155,1365,1500,2310*2):
        check(d)
