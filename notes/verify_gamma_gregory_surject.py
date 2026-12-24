from flint import fmpq as Q, fmpz_mat as Mat, fmpq_mat as Rat
from math import lcm


def check(n):
    h=[Q(1)]
    for i in range(1,6*n):
        h.append(-sum(h[j]/(i-j+1) for j in range(i)))
    a=[-h[i]/i for i in range(1,len(h))]
    den=lcm(*(int(x.q) for x in a))
    goal=lcm(*(int(x.q) for x in a[:n]))
    for m in range(n,5*n+1):
        g=Mat([[int(den*a[i+j]) for i in range(n)] for j in range(m)])
        t,b=g.hnf(transform=True)
        d=Mat(t.tolist()[:n])
        x=Rat(d).inv()*(den//goal)
        if all(y.q==1 for y in x.entries()):
            u=Mat([[int(c) for c in v] for v in x.tolist()])*Mat(b.tolist()[:n])
            assert u*g==Mat([[int(i==j)*(den//goal) for i in range(n)] for j in range(n)])
            print(n,m,flush=True)
            return
    raise ArithmeticError(n)


if __name__=='__main__':
    for n in range(1,13):
        check(n)
