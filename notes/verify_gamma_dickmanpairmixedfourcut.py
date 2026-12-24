"""Check the four simultaneous congruences and the two zero-order choices."""
from math import factorial as f, lcm, comb
from flint import fmpq as Q, fmpq_poly as P, fmpq_mat as Mat
from verify_gamma_dickmanpairmixedsix import solution, x, b, c


def check(J,n,mode,slack):
    k = (J-3*n-slack)//(3 if mode else 1)
    assert k>0
    exp = [P([Q((-z)**j,f(j)) for j in range(k)]) for z in b]
    ein = [P([0]+[Q(-(-z)**j,j*f(j)) for j in range(1,k)]) for z in b]
    def tests(row):
        if mode:
            return [row[i][j] for i in (0,2,3) for j in range(k)]
        v = sum(c[i]*(exp[i]*row[i+1]/b[i]-x*row[0]*ein[i]) for i in range(3))
        return [v[j] for j in range(k)]
    basis = [[x**j/f(j)]+[P([Q(f(j-l),f(j))*Q(-1,z)**(j-l) for l in range(j+1)]) for z in b]
             for j in range(J+1)]
    eq = [[comb(m+j,j)*Q(-1,z)**(m+j) for j in range(J+1)] for m in range(1,n+1) for z in b]
    eq.extend(map(list,zip(*map(tests,basis))))
    v = solution(eq)
    multiplier = f(J)*4**J*lcm(*(int(t.q) for t in v))
    row = [sum(multiplier*t*p[i] for t,p in zip(v,basis)) for i in range(4)]
    target = [sum(f(l)*Q(-1,z)**l for l in range(J+n+1)) for z in b]
    rows = []
    for step in range(J-3*n-(3 if mode else 1)*k+10):
        assert all(t.q==1 for p in row for t in p.coeffs())
        assert not any(tests(row))
        rows.append([p(1) for p in row])
        for i, z in enumerate(b):
            den = int(((rows[-1][i+1]-target[i]*rows[-1][0])/(f(J)*f(n))).q)
            assert den & (den-1)==0
        if Mat(rows).rank()==4:
            return step
        row = [x*row[0].derivative()+row[0]]+[x*p.derivative()-z*x*(p-row[0]) for z,p in zip(b,row[1:])]
    raise AssertionError((J,n,k,mode))


if __name__ == "__main__":
    for mode in (0,1):
        results = [check(3*n+l,n,mode,s) for n in range(1,9)
                   for l in (6,8,10,15) for s in (0,1,2)]
        print(mode,len(results),min(results),max(results))
