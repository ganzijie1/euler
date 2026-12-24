"""Find exact independent polynomial pairs for rational and quadratic examples."""
from math import factorial, log, ceil
from fractions import Fraction
from flint import fmpz_mat, fmpz_poly

def case(n,d):
    H=sum(Fraction(1,j) for j in range(1,n+1))
    # x = H-1/2 or H-sqrt(2).
    a,b=(H-Fraction(1,2),0) if d==1 else (H,-1)
    M=ceil(log(n)**2)
    F=factorial(n)
    scale=a.denominator**M
    u,v=scale,0
    powers=[]
    for _ in range(M+1):
        assert int(u)==u and int(v)==v
        powers.append((int(u),int(v))[:d])
        u,v=a*u+2*b*v,b*u+a*v
    cols=[tuple(-F*y for y in col) for col in powers]+powers
    size=len(cols)
    rows=[[int(i==j) for j in range(size)]+[F**5*z for z in col] for i,col in enumerate(cols)]
    reduced=fmpz_mat(rows).lll().tolist()
    pairs=[]
    for row in reduced:
        if any(row[size:]):
            continue
        P=fmpz_poly(row[:M+1])
        Q=fmpz_poly(row[M+1:size])
        def evaluate(R):
            return [sum(int(R[i])*pow_i[k] for i,pow_i in enumerate(powers)) for k in range(d)]
        x=evaluate(P)
        assert [F*y for y in x]==evaluate(Q)
        if not any(x):
            continue
        if pairs and pairs[0][0]*Q==pairs[0][1]*P:
            continue
        pairs.append((P,Q,max(abs(int(t)) for t in row)))
        if len(pairs)==2:
            break
    assert len(pairs)==2
    det=pairs[0][0]*pairs[1][1]-pairs[0][1]*pairs[1][0]
    A,B=a.numerator,a.denominator
    minimum=fmpz_poly([-A,B]) if d==1 else fmpz_poly([A*A-2*B*B,-2*A*B,B*B])
    assert det and not det%minimum
    print(n,d,'log height sum / n for found pair',round(sum(log(t) for _,_,t in pairs)/n,4))

for k in (20,40,80):
    for deg in (1,2):
        case(k,deg)

