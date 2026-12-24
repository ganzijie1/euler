from math import comb, isqrt, prod
from sympy import factorint, primerange
from flint import fmpz_mat

def run(M,targets):
    # Columns are positive-order binomial moments, followed by total mass.
    rows=[]
    checks=0
    basis={}
    for a in range(1,max(targets)+1):
        v=[comb(a,k) for k in range(1,M)]+[1]
        factors=factorint(a)
        if factors.get(a)==1:
            basis[a]=v
        else:
            for p,e in factors.items():
                v=[x-e*y for x,y in zip(v,basis[p])]
            rows.append(v)
        if a not in targets:
            continue
        H=fmpz_mat(rows).hnf()
        rows=[[int(t) for t in r] for r in H.tolist() if any(r)]
        assert len(rows)==M and not any(rows[-1][:-1])
        b=rows[-1][-1]
        expected=prod(p**((M-1)//(p-1)) for p in primerange(isqrt(a)+1,M+1))
        assert b==expected,(M,a,b,expected)
        checks+=1
    print(M,checks,'verified')

if __name__=='__main__':
    for M in (7,9,12,16,20,23,29,35):
        start=next(i for i in range(M*M+1) if i**5>=M**9)
        targets={start,M*M}
        for p in primerange(2,M+1):
            if p*p>start:
                targets.update((p*p-1,p*p))
        run(M,targets)
