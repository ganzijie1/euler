"""Integer image of signed Sondow log relations, with witnesses."""
from math import comb, lcm, gcd
from fractions import Fraction
from sympy import Matrix, eye, factorint
from sympy.matrices.normalforms import hermite_normal_form


def image(n, s, r):
    M = 2*n+r
    d = lcm(*range(1,M+1))
    H = [0]
    for k in range(1,M+1):
        H.append(H[-1]+d//k)
    a = [comb(n,k)**2 for k in range(n+1)]
    W = [0]
    for k in range(n):
        W.append(W[-1]+2*a[k]*(H[n-k]-H[k]))
    shifts = range(s,r+1)
    rows = {}
    for h in shifts:
        for j in range(1,n+1):
            for p,e in factorint(n+h+j).items():
                rows.setdefault(p,[0]*len(shifts))[h-s] += e*W[j]
    T = [sum(a[k]*H[n+h+k] for k in range(n+1)) for h in shifts]
    B = Matrix([T,[1]*len(shifts),*rows.values()])
    # Stacking I above B retains each unimodular change of columns.
    R = hermite_normal_form(eye(len(shifts)).col_join(B))
    V = R[:len(shifts),:]
    assert B*V == R[len(shifts):,:]
    assert abs(V.det()) == 1
    cols = [i for i in range(len(shifts)) if R[len(shifts)+2:,i].is_zero_matrix
            and not R[len(shifts):len(shifts)+2,i].is_zero_matrix]
    return d*sum(a), R[len(shifts):len(shifts)+2,cols], V[:,cols]


if __name__ == '__main__':
    for n in range(1,11):
        D,L,V = image(n,0,2*n+5)
        if L.cols == 2:
            b,t,m = int(L[0,0]),int(L[0,1]),int(L[1,1])
            assert b>0 and m>0 and L[1,0]==0
            print(n,D,b,t,m,gcd(D*m,gcd(b,t)))
            if n==1:
                H = [sum((Fraction(1,j) for j in range(1,i+1)),Fraction())
                     for i in range(10)]
                for i in range(2):
                    c = list(map(int,V[:,i]))
                    assert sum(c)==i
                    assert sum(v*(H[h+1]+H[h+2]) for h,v in enumerate(c)) == Fraction(1-i,2520)
                    for p in (2,3,5,7):
                        assert sum(v*factorint(h+2).get(p,0) for h,v in enumerate(c))==0
                print(V)
