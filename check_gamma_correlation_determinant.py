"""Exact checks of homogeneous changes of basis and overlapping windows."""
from itertools import combinations
from math import gcd
from flint import fmpz_mat


def H(m,q,p):
    return [q**(m-j)*p**j for j in range(m+1)]


def row(m,q,p,a,d):
    return [d*x for x in H(m+1,q,p)]+[a*x for x in H(m,q,p)]


def check(m):
    size = 2*m+3
    old,new,sub,curve = [],[],[],[]
    q,p = 1,0
    u,v = 0,1
    for i in range(size+2):
        Q,P = 89*q+144*p,55*q+89*p
        a,d = i**3+2,3*i+7
        old.append(row(m,Q,P,a,d))
        new.append(row(m,q,p,a,d))
        sub.append(row(m,q,p,a-7*d*Q,d))
        A,B = Q**(m+1)+P**(m+1),Q**m
        assert gcd(A,B)==1
        curve.append(row(m,Q,P,A,B))
        q,p,u,v = u,v,q+(i+1)*u,p+(i+1)*v
    nonzero = 0
    for indices in combinations(range(size+2),size):
        def minor(rows):
            return abs(fmpz_mat([rows[i] for i in indices]).det())
        assert minor(old)==minor(new)==minor(sub)
        nonzero += int(minor(old)>0)
    assert nonzero
    for w in (curve[1:],curve[:-1]):
        assert fmpz_mat(w).rank()==size-1
    print(m,size,nonzero)


if __name__=='__main__':
    for degree in range(7):
        check(degree)
