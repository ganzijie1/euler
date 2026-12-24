from math import comb, lcm, log
from flint import fmpz_mat
from sympy import primerange, prevprime
from verify_gamma_sondow_integerpart import data


def reduce(n,m,integral=False,gap=None):
    _,a,f,_,_=data(n)
    w = [0]+list(map(int,f.coeffs()))
    rows = [[] for _ in range(m-n+1)]
    for p in primerange(2,m+1):
        col = [0]*len(rows)
        q = p
        while q<=m:
            for j in range(q,m+1,q):
                for s in range(max(0,j-n),min(j,m-n+1)):
                    col[s] += w[j-s]
            q *= p
        for r,x in zip(rows,col):
            r.append(x)
    if integral:
        d = lcm(*range(1,m+1))
        h = [0]
        for i in range(1,m+1):
            h.append(h[-1]+d//i)
        for s,r in enumerate(rows):
            r.append(sum(int(c)*h[i+s] for i,c in enumerate(a.coeffs()))%d)
        rows.append([0]*(len(rows[0])-1)+[d])
    if gap:
        rows = [rows[0]]+rows[gap:]
    size = len(rows)
    target = [int(i==0 if gap else i<=m-n) for i in range(size)]
    weight = 1 << (5*n)
    scale = weight**2
    matrix = fmpz_mat([[int(i==j) for j in range(size)]+
                       [weight*target[i]]+[scale*x for x in row]
                       for i,row in enumerate(rows)])
    reduced = matrix.lll(delta=0.98)
    for r in reduced.tolist():
        if abs(r[size])==weight and not any(r[size+1:]):
            b = [int(x)*(1 if r[size]>0 else -1) for x in r[:size]]
            assert sum(x*y for x,y in zip(b,target))==1
            assert not any((fmpz_mat([b])*fmpz_mat(rows)).tolist()[0])
            if gap:
                b = [b[0]]+[0]*(gap-1)+b[1:]
            return b[:m-n+1]


if __name__=="__main__":
    for n in range(3,14):
        p = int(prevprime(n+1))
        b = reduce(n,p*p)
        print(n,(sum(map(abs,b)), max(map(abs,b)), round(log(sum(map(abs,b)))/n,3)) if b else None,flush=True)
