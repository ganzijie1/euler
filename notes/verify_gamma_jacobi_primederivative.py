from math import comb
from sympy import primerange, factorint
from flint import fmpq as Q, nmod_mat


def check(p):
    h = p//5
    primes = list(primerange(2,p+1))
    H = [Q(0)]
    for j in range(1,p+1):
        H.append(H[-1]+Q(1,j))
    B = {}
    for j in range(h+1,p-h+1):
        s = p+1-j
        B[j] = [((factorint(p+1).get(l,0)-s*factorint(s).get(l,0))*pow(j,-1,p)
                 if l<=p-h else (l if l<p else 1)*pow((l-1)*(l-s),-1,p))%p
                for l in primes]
    for d in [2,3,h]:
        rows = []
        S = comb(p+d-1,d)
        for j in range(h+d,p-h+1):
            w = [comb(j-1,k)*comb(p-j+d,d-k) for k in range(d+1)]
            assert sum(w)==S
            a = sum(x*(H[p]+H[j-k]) for k,x in enumerate(w))
            assert (a-Q(1,j)).p%p==0
            r = [comb(j-1,k)*comb(p-j+d,d-1-k) for k in range(d)]
            for k in range(d+1):
                assert d*w[k]==((p+1-j+k)*r[k] if k<d else 0)+((j-k)*r[k-1] if k else 0)
            for k in range(d):
                assert ((j-k-1)*r[k]-(-1)**(d-1-k)*(j-1)*comb(j-2,d-1)*comb(d-1,k))%p==0
            row = [sum(r[k]*B[j-k][i] for k in range(d))*pow(d,-1,p)%p
                   for i in range(len(primes))]
            rows.append(row+[S//p%p,pow(j,-1,p)])
        assert nmod_mat(rows,p).rank()==len(primes)+2,(p,d)


if __name__=='__main__':
    for p in primerange(47,200):
        check(p)
    print('verified weights, differences and mod ranks')
