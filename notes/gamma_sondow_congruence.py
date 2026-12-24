"""Force divisibility by the full mass generator before weighted reduction."""
from math import comb, gcd
from fractions import Fraction
from flint import fmpz_mat
from notes.gamma_sondow_weighted import kernel, dyadic


def congruence(n,r,moment=True):
    d,A,R,L = kernel(n,0,r,moment)
    a = [int(sum(row))*d*comb(2*n,n) for row in R.tolist()]
    b = [int(sum(x*y for x,y in zip(row,A))) for row in R.tolist()]
    M = gcd(*a)
    assert M
    G = gcd(M,*b)
    H,V = fmpz_mat([[x%M] for x in b]+[[M]]).hnf(transform=True)
    assert H[0,0]==G
    K = fmpz_mat([row[:-1] for row in V.tolist()[1:]])
    assert abs(K.det())==M//G
    W,U = (K*L).lll(transform=True)
    assert W==U*K*L
    pairs = U*K*fmpz_mat(list(map(list,zip(a,b))))
    assert pairs==U*K*R*fmpz_mat([[d*comb(2*n,n),x] for x in A])
    return W,pairs,d,M,G


def test(n,r,moment=True):
    W,pairs,d,M,G = congruence(n,r,moment)
    candidates = []
    for (p,q),row in zip(pairs.tolist(),W.tolist()):
        assert p%M==q%M==0
        if p:
            t = sum(abs(int(x)) for x in row)
            candidates.append((Fraction(t,d*M),int(p)//M,int(q)//M))
    E,p,q = min(candidates)
    F,u,v = min(t for t in candidates if p*t[2]!=q*t[1])
    assert 0<abs(p*v-q*u)<=abs(p)*F+abs(u)*E
    print("pair",n,float(F),u,v,p*v-q*u,flush=True)
    lo,hi = dyadic(6)
    assert (p*lo-q)*(p*hi-q)>0
    assert max(abs(p*lo-q),abs(p*hi-q))<E
    print(n,r,M//G,float(E),p,q,float(abs(p*lo-q)),flush=True)
    return F


if __name__ == '__main__':
    for n,num,power in ((12,166,12),(16,101,15),(20,122,19),(24,547,23),(28,781,27)):
        assert test(n,3*n)<Fraction(num,10**power)
