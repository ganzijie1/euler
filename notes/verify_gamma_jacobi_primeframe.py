"""Compare divided Jacobi log rows with their finite field formulas."""
from math import comb
from sympy import primerange, factorint
from flint import nmod_mat


def check(p):
    h = p//5
    primes = list(primerange(2,p+1))
    fac = [factorint(n) for n in range(p+2)]
    columns = []
    for s in range(h+1,p-h+1):
        j = p+1-s
        logs = dict.fromkeys(primes,0)
        for n in range(s,p+2):
            c = (-1)**(p+1-n)*comb(p,n-1)*comb(p-1+n-s,p-1)*n
            for l,e in fac[n].items():
                logs[l] += c*e
        col = []
        for l in primes:
            if l<=p-h:
                scale = p
                expected = (fac[p+1].get(l,0)-s*fac[s].get(l,0))*pow(j,-1,p)
            else:
                scale = p**(2+(l==p))
                expected = (l if l<p else 1)*pow((l-1)*(l-s),-1,p)
            assert (logs[l]-scale*expected)%(scale*p)==0,(s,l,p)
            col.append(expected%p)
        col.extend([1,pow(j,-1,p)])
        columns.append(col)
    assert nmod_mat(columns,p).rank()==len(primes)+2,p


if __name__=='__main__':
    for p in primerange(31,300):
        check(p)
    print('verified divided rows and ranks for 31 <= p < 300')
