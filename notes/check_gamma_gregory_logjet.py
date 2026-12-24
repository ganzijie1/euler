from math import comb
from flint import fmpz_mat
from sympy import isprime, factorint
from check_gamma_gregory_supportjet import ratios


def matrix(N,r):
    facts=[factorint(a) for a in range(1,N+1)]
    primes=[q for q in range(2,N+1) if isprime(q)]
    rows=[]
    for j in range(N-r):
        col=dict.fromkeys(primes,0)
        for i in range(r+1):
            for p,v in facts[i+j].items():
                col[p]+=(-1)**i*comb(r,i)*v
        rows.append(list(col.values())+[1])
    return fmpz_mat(rows)


def direct(N,r):
    H=matrix(N,r).hnf()
    return max([0]+[row[-1] for row in H.tolist() if not any(row[:-1])])


def jets(N):
    basis=[]
    for a in range(1,N+1):
        if isprime(a):
            continue
        f=factorint(a)
        basis.append([comb(a-1,k)-sum(v*comb(p-1,k) for p,v in f.items()) for k in range(N)])
    h=fmpz_mat(basis).hnf()
    out={}
    for row in h.tolist():
        j=next(k for k,x in enumerate(row) if x)
        out[j]=int(row[j])
    return out


def test(N):
    j=jets(N)
    b=ratios(N)
    overlaps=[]
    for r in range(1,N):
        for p in factorint(b[r]):
            if p>2*(N**.5+1) and N%p and r in j and j[r]%p==0:
                overlaps.append((r,p))
    return overlaps


if __name__=='__main__':
    for n in range(10,86):
        collisions=test(n)
        if collisions:
            print(n,collisions,flush=True)
