"""Test the moment recurrences and ranks by stepping the first index."""
from math import factorial
from functools import lru_cache
import sympy as sp

i,j,n = sp.symbols('i j n')
k = (n-i-5*j)/7
c = sp.Rational(14,5)
basis = [(a,b) for b in range(4) for a in range(10 if b<2 else 4)]
rules = [
    (10,0,sp.ff(i,5)**2,j**2/c**2,5,-1),
    (4,2,sp.ff(i,2)**2*j**2,c**4*k**2,2,1),
    (0,4,sp.ff(j,2)**2,c**6*sp.ff(i,3)**2*k**2,-3,2),
    (0,14,sp.ff(j,7)**2,c**24*sp.ff(k,5)**2,0,7),
]


@lru_cache(None)
def reduce_term(a,b):
    if (a,b) in basis:
        return {(a,b):sp.Integer(1)}
    for r,s,lhs,rhs,u,v in rules[:3]:
        if a>=r and b>=s:
            return reduce_poly((i**r*j**s-lhs)*i**(a-r)*j**(b-s)
                               +rhs*(i+u)**(a-r)*(j+v)**(b-s))


def reduce_poly(P):
    result = {}
    for (a,b),value in sp.Poly(P,i,j).terms():
        for key,x in reduce_term(a,b).items():
            result[key] = result.get(key,0)+x*value
    return {key:sp.expand(x) for key,x in result.items()}


def compile_rows():
    rows = []
    for a,b in basis:
        values = reduce_poly(i**2*(i-1)**a*j**b)
        rows.append([sp.Poly(values.get(key,0),n).all_coeffs() for key in basis])
    return rows


def evaluate(rows, p):
    def poly(seq):
        return [int(sp.numer(x))*pow(int(sp.denom(x)),-1,p)%p for x in seq]
    coeff = [[poly(seq) for seq in row] for row in rows]
    def matrix(N):
        def ev(seq):
            v = 0
            for x in seq:
                v = (v*N+x)%p
            return v
        return [[ev(seq) for seq in row] for row in coeff]
    return matrix


def moments(N,p):
    v = [0]*28
    for b in range(N//5+1):
        for d in range((N-5*b)//7+1):
            a = N-5*b-7*d
            w = pow(14*pow(5,-1,p),2*b-2*d,p)*pow(factorial(a)*factorial(b)*factorial(d),-2,p)
            for s,(r,t) in enumerate(basis):
                v[s] = (v[s]+w*a**r*b**t)%p
    return v


def check_rank(matrix,p,N,steps):
    pivots = {}
    rows = [[int(a==b) for b in range(28)] for a in range(28)]
    for h in range(max(steps)+1):
        if h in steps:
            v = rows[0].copy()
            for i0,x in enumerate(v):
                if x:
                    if i0 not in pivots:
                        pivots[i0] = [z*pow(x,-1,p)%p for z in v]
                        break
                    v[:] = [(a-x*b)%p for a,b in zip(v,pivots[i0])]
        new = []
        for row in matrix(N-h):
            terms = [(x,r) for x,r in zip(row,rows) if x]
            new.append([sum(x*r[b] for x,r in terms)%p for b in range(28)])
        rows = new
    assert len(pivots)==28, len(pivots)


def direct_rules(N,p):
    for r,s,lhs,rhs,u,v in rules:
        for a,b in [(0,0),(1,2)]:
            poly = sp.Poly((lhs*i**a*j**b-rhs*(i+u)**a*(j+v)**b).subs(n,N),i,j)
            terms = [(x,y,int(sp.numer(z))*pow(int(sp.denom(z)),-1,p)%p)
                     for (x,y),z in poly.terms()]
            total = 0
            for j0 in range(N//5+1):
                for k0 in range((N-5*j0)//7+1):
                    i0 = N-5*j0-7*k0
                    w = pow(14*pow(5,-1,p),2*j0-2*k0,p)*pow(factorial(i0)*factorial(j0)*factorial(k0),-2,p)
                    total += w*sum(z*i0**x*j0**y for x,y,z in terms)
            assert total%p == 0


if __name__ == '__main__':
    for p in [1009,10007]:
        direct_rules(100,p)
    print('direct identities verified',flush=True)
    mat = compile_rows()
    for p in [1009,10007]:
        matrix = evaluate(mat,p)
        for N in [35,59,100]:
            base = moments(N,p)
            assert [sum(a*b for a,b in zip(row,base))%p for row in matrix(N)] == moments(N-1,p)
        for steps in [range(0,196,7), [7*(s+s//3) for s in range(28)]]:
            check_rank(matrix,p,650,steps)
        for u in range(1,7):
            steps = [7*s for s in range(14)] + [5*u+7*(s+s//3) for s in range(14)]
            check_rank(matrix,p,650,steps)
        print(p, 'verified')
