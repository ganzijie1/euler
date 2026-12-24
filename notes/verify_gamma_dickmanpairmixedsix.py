"""Check both expansions and evaluated rank with exact rational arithmetic."""
from math import factorial as fact, lcm, comb
from flint import fmpq as Rat, fmpq_poly as Poly, fmpq_mat as Mat

x = Poly([0, 1])
b = (1, 2, 4)
c = (1, -2, 1)


def solution(eqs):
    red, rank = Mat(eqs).rref()
    dim = red.ncols()
    piv = {next(j for j in range(dim) if red[i,j]):i for i in range(rank)}
    free = next(j for j in range(dim) if j not in piv)
    return [-red[piv[j],free] if j in piv else Rat(j == free) for j in range(dim)]


def check(a, u, k, r, rho, low=None, vanish=0):
    h = a+u
    if low is None:
        low = k
    length = max(k, low)
    slack = 3*h+2*u-r-2*k-3*low-vanish
    def exp(beta):
        return Poly([Rat(beta**j, fact(j)) for j in range(length)])

    ein = [Poly([0]+[Rat(-(-beta)**j, j*fact(j)) for j in range(1,length)]) for beta in b]
    lam = [-x*sum(w*g for w,g in zip(c,ein)), x*(rho-ein[0]),
           *(exp(-beta)*Rat(w,beta) for beta,w in zip(b,c)), x]

    def operator(row):
        a0, star, *ps, q = row
        return [x*(a0.derivative()-sum(beta*p for beta,p in zip(b,ps))),
                x*(star.derivative()-ps[0])+q,
                *(x*p.derivative()+(1+beta*x)*p for p,beta in zip(ps,b)),
                x*q.derivative()]

    def rem(row, l, star):
        val = row[star][l] if l >= 0 else Rat(0)
        for beta, p in list(zip(b, row[2:5]))[:1 if star else 3]:
            val += sum(p[j]*fact(j-l)*Rat(-1,beta)**(j-l)
                       for j in range(max(0,l), p.degree()+1))
        return val

    base = []
    for i in range(2,6):
        for j in range((u if i==5 else h)+1):
            row = [Poly([]) for _ in range(6)]
            row[i] = x**j/fact(j)
            row[0] = Poly([-rem(row, l, 0) for l in range(h+1)])
            row[1] = Poly([-rem(row, l, 1) if l>u else 0 for l in range(h+1)])
            base.append(row)
    base.extend([[Poly([]), x**j/fact(j), *[Poly([]) for _ in range(4)]] for j in range(u+1)])
    def err(row):
        factor = exp(1)*row[2]
        return ([factor[l] for l in range(vanish)]+
                [(row[i]-factor*lam[i])[l] for i in (0,1,3,4,5)
                 for l in range(k if i in (1,5) else low)])

    eqs = [[rem(row, -m, 0) for m in range(1,r+1)]+err(row) for row in base]
    co = solution(list(map(list, zip(*eqs))))
    scale = 4**h*fact(h)*lcm(*(int(v.q) for v in co))
    row = [sum(p[i]*v*scale for p,v in zip(base,co)) for i in range(6)]
    if not all(row[2:]):
        assert u <= slack+vanish+14 or r <= 2*(h-low+1)
        return -1
    vals = []
    for step in range(slack+20):
        assert all(z.q == 1 for p in row for z in p.coeffs())
        assert not any(err(row))
        for idx, cap in [(0,-r-1),(1,u)]:
            assert not any(rem(row,l,idx) for l in range(cap+1, h+step+1))
            for l in range(cap-2, cap+1):
                val = rem(row,l,idx)
                val = val/(fact(h)*fact(r+1)) if idx==0 else val*lcm(*range(1,h+2))/fact(a)
                den = int(val.q)
                assert den & (den-1) == 0
        vals.append([p(1) for p in row])
        if Mat(vals).rank() == 6:
            return step
        row = operator(row)
    raise AssertionError((a,u,k,r,rho))


if __name__ == "__main__":
    for group in [range(5,14), range(18,21)]:
        tests = [check(a,u,k,3*(a+u)+2*u-5*k-slack,rho)
                 for a in group for u in (a-2,a-1) for k in (u+1,u+2)
                 for slack in (0,1) for rho in (Rat(0),Rat(4,7))]
        print(group, len(tests), "degenerate", tests.count(-1), "max derivative", max(tests),flush=True)
