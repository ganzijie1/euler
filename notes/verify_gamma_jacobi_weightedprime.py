"""Exact identities for the divided Euler derivative of adjacent columns."""
from math import comb
from flint import fmpq as Q,nmod_mat
from sympy import primerange,factorint


def check(p):
    h=p//5
    primes=list(primerange(2,p+1))
    fac=[factorint(n) for n in range(p+2)]
    H=[Q(0)]
    for i in range(1,p+1):
        H.append(H[-1]+Q(1,i))
    rows=[]
    for s in range(h+1,p-h+1):
        j=p+1-s
        mass=0
        a=Q(0)
        log=dict.fromkeys(primes,0)
        for n in range(s,p+2):
            x=(-1)**n*comb(p,n-1)*comb(p-1+n-s,p-1)*n*(n-1)
            assert x%p==0
            c=x//p
            mass+=c
            a+=c*H[n-1]
            for l,e in fac[n].items():
                log[l]+=c*e
        assert mass==(p-1)*j+p+1
        assert (a-s*H[s-1]-Q(1,j)).p%p==0
        row=[]
        for l in primes:
            if l<=p-h:
                expected=s*fac[s].get(l,0)
                scale=1
            else:
                expected=(1 if l==p else l)*pow(l-s,-1,p)
                scale=p**(1+(l==p))
            assert (log[l]-expected*scale)%(scale*p)==0
            row.append(expected%p)
        rows.append(row+[1,mass%p,int(a.p)*pow(int(a.q),-1,p)%p])
    assert nmod_mat(rows,p).rank()==len(primes)+3,p


if __name__=='__main__':
    for p in primerange(31,200):
        check(p)
    print('all weighted rows and ranks checked')
