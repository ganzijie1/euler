"""Verify the simultaneous congruences for divided-power log integrals."""
from math import comb, lcm, isqrt
from fractions import Fraction as Q
from sympy import primerange


def powers(m):
    for p in primerange(2,m+1):
        q = p
        while q*p <= m:
            q *= p
        yield p,q


def solve(m,k,b,second=False):
    harmonic = [Q(0)]
    for j in range(1,m+k+1):
        harmonic.append(harmonic[-1]+Q(1,j))
    def mod(x,q):
        return (x.numerator * pow(x.denominator,-1,q)) % q
    def series(j,i):
        return (-1)**i*comb(j,i)*harmonic[j]-sum(
            Q((-1)**(i-a)*comb(j,i-a),a) for a in range(1,i+1))
    target = [b*series(m,k-r) for r in range(1,k+1)]
    crt = {}
    for p,q in powers(m):
        if q < k:
            columns = list(range(m//2-k,m-k+1))
        else:
            s = m//q*q
            columns = [s-h for h in range(1,k+1)]
        if second and p==q and q>=k and m//p>=2:
            r = m//p
            t = harmonic[r]**2-sum(Q(1,i*i) for i in range(1,r+1))
            first = mod((-b*t/2+b*harmonic[r]*harmonic[r-2])*(r-1),p)
            extra = (first+mod(b*harmonic[r],p))%p
            # Place the correction in the second block via a single column
            # starting immediately before the previous multiple.
            j0 = s-p-1
            coeff = extra*(r-1)%p
            crt.setdefault(j0,[]).append((p,coeff))
        else:
            coeff = 0
        # Solve over the full prime power by elimination.
        mat = [[mod(Q(q,r*comb(j+r,r)),q) for j in columns]
               + [mod(q*target[r-1],q)] for r in range(1,k+1)]
        if coeff:
            for r,row in enumerate(mat,1):
                row[-1] = (row[-1]-coeff*mod(Q(q,r*comb(j0+r,r)),q))%q
        for i in range(k):
            pivot = next(l for l in range(i,len(columns)) if mat[i][l]%p)
            columns[i],columns[pivot] = columns[pivot],columns[i]
            for row in mat:
                row[i],row[pivot] = row[pivot],row[i]
            inv = pow(mat[i][i],-1,q)
            mat[i] = [v*inv%q for v in mat[i]]
            for j in range(k):
                if i != j:
                    mat[j] = [(a-mat[j][i]*c)%q for a,c in zip(mat[j],mat[i])]
        for j,row in zip(columns,mat):
            crt.setdefault(j,[]).append((q,row[-1]))
    u = [0]*(m+k+1)
    u[m] = b
    for j,conditions in crt.items():
        L = lcm(*range(j+1,j+k+1))
        assert (comb(j+k,k)*lcm(*range(1,k+1)))%L == 0
        c = sum((L//q)*pow(L//q,-1,q)*r for q,r in conditions)%L
        for h in range(k+1):
            u[j+h] += (-1)**h*comb(k,h)*c
    for i in range(k):
        assert sum(x*comb(j,i) for j,x in enumerate(u)) == b*comb(m,i)
        assert sum(x*series(j,i) for j,x in enumerate(u) if x).denominator == 1
    return u


if __name__ == '__main__':
    count = 0
    for m in [12,18,25,36,49,60,100,127,192,256,500]:
        for k in sorted({1,isqrt(m),max(1,m//50),min(24,m//3)}):
            for b in [1,-1234567]:
                solve(m,k,b)
                count += 1
    print("Verified",count,"sets of congruences")
