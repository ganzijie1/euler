from itertools import combinations
from flint import fmpq as R, fmpq_mat as Mat
from math import prod, factorial


def check(M):
    H=[R(0)]
    for k in range(1,2*M+3):
        H.append(H[-1]+R(1,k))
    count=0
    for n in range(1,5):
        values={}
        sets=list(combinations(range(M+1),n+1))
        for X in sets:
            for Y in sets:
                def det(z):
                    return Mat([[H[i+j]-z for j in Y] for i in X]).det()
                v=det(0)
                b=v-det(1)
                r=v/b
                assert 2*H[n]<=r<=H[n]+H[X[-1]+Y[-1]-n]
                if Y==sets[0]:
                    assert b==R((-1)**n*prod(y-x for x,y in combinations(X,2))*
                                prod(factorial(i) for i in range(n)),
                                prod(x+j for x in X for j in range(1,n+1)))
                for i,x in enumerate(X):
                    if x and (not i or X[i-1]<x-1):
                        Z=X[:i]+(x-1,)+X[i+1:]
                        assert values[Z,Y]<r
                values[X,Y]=r
                count+=1
    return count


if __name__=='__main__':
    print(check(7))
