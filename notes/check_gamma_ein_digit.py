"""Search small integer digit solutions and check the exact polynomial."""
from scipy.optimize import milp, Bounds, LinearConstraint
import numpy as np
from math import comb


def test(p, t, L, s, H):
    entries = {}
    for i in range(s+1):
        for j in range(max(0,L-i),L+1):
            bound = H if j == L else p-1
            entries[i,j] = bound
    def row(i,j,l):
        return sum(comb(j,h)*p**(j-h)*t**h*comb(i+h,l)*(-p)**(i+h-l)*(p+1)**(s+L-i-h)
                   for h in range(j+1) if i+h>=l)
    mat = [[row(i,j,l) for i,j in entries] for l in range(L)]
    high = np.array(list(entries.values()))
    low = -high
    low[0] = 1
    ans = milp(np.zeros(len(entries)), integrality=1,bounds=Bounds(low,high),
               constraints=LinearConstraint(mat,0,0),options={'time_limit':0.6})
    if ans.x is None:
        return None
    coeff = {ij: round(a) for ij,a in zip(entries,ans.x) if round(a)}
    assert coeff[0,L]==1 and all(abs(a)<=entries[ij] for ij,a in coeff.items())
    poly = [0]*(s+L+1)
    for (i,j),a in coeff.items():
        for h in range(j+1):
            poly[i+h] += a*comb(j,h)*p**(j-h)*t**h
    for _ in range(L):
        out = []
        for a in poly:
            a -= (p+1)*out[-1] if out else 0
            assert a % p == 0
            out.append(a//p)
        assert out.pop() == 0
        poly = out
    return coeff,poly


if __name__ == "__main__":
    # Deterministic independent verification of the small certificate.
    from sympy import symbols, expand
    u,y = symbols("u y")
    P = (1+u)*y**3-u**3+u**3*y-2*u**4
    assert expand(P.subs(y,3+5*u)-(3+4*u)**3*(1+2*u)) == 0
    print("Exact digit certificate verified")
