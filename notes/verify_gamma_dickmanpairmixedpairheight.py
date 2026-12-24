"""Two adjacent terms, exact affine minimum in the maximum norm."""
from flint import fmpz_mat as Mat, fmpq_mat as Rat, fmpq as Q
from math import factorial, log
from itertools import product


def rows(a):
    # Use the recurrence directly on the two original scalar functions.
    h = sum(Q(1,i) for i in range(1,a+2))
    f = factorial(a)
    result = []
    for l,b in enumerate((1,2,4)):
        v,V = Q(0),Q(b)
        u,U = Q(1),Q(1-b)
        num = b
        den = 2
        for i in range(1,a+1):
            c = 2+Q(b,i)
            v,V = V,c*V-v
            u,U = U,c*U-u+Q(num*(i*i+(1-2*b)*i-b),den*i)
            num *= b
            den *= i+2
        for p,q in [(v,u),(V,U)]:
            row = [p*f,l*p*f,(q+2*h*p)*f*(a+1)]
            assert all(x.q==1 for x in row)
            result.append(list(map(int,row)))
    return Mat(result),f,h


def solve(a, rho=Q(0)):
    R,f,h = rows(a)
    echelon,T = R.hnf(transform=True)
    target = Mat([[f,0,int((2*h-rho)*f*(a+1))]])
    top = Rat(echelon.tolist()[:3])
    coeff = Rat(target)*top.inv()
    assert all(x.q==1 for x in coeff.entries())
    point = Mat([[int(x) for x in coeff.entries()]+[0,0,0]])*T
    assert point*R == target
    lat = Mat(T.tolist()[3:]).lll()
    # A right inverse recovers the three integer coordinates of a lattice point.
    right = Rat(lat.transpose())*Rat(lat*lat.transpose()).inv()
    projected = Rat(point)*right
    mid = Mat([[(2*x.p+x.q)//(2*x.q) for x in projected.entries()]])
    p = point-mid*lat
    best = max(map(abs,p.entries()))
    bound = [int(2*best*sum(abs(right[j,i]) for j in range(6)))+1 for i in range(3)]
    for ijk in product(*(range(-b,b+1) for b in bound)):
        val = max(map(abs,(p+Mat([list(ijk)])*lat).entries()))
        best = min(val,best)
    return log(int(best))/log(f), log(int(best))-log(f), int(best).bit_length()


if __name__ == "__main__":
    for a in (10,20,40,80,160,320,640):
        print(a,solve(a),flush=True)
