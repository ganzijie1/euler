from verify_gamma_derangement_bridge import pair
from math import comb, factorial, lcm, gcd
from flint import fmpz_mat as Mat


def vector(n,k):
    w=[comb(n,j)**2*factorial(j)*comb(k+j,j) for j in range(n+1)]
    return Mat([[sum(v*(j-n)**r for j,v in enumerate(w))] for r in range(3)])


def check(n):
    start=4*n
    X=vector(n,start)
    E=Mat([[1,0,0]])
    rows=[]
    P=Mat([[1,0,0],[0,1,0],[0,0,1]])
    for k in range(start,start+16):
        L=n+k+1
        M=Mat([[L,1,0],[0,L,1],[n*n,2*n,1]])
        A,B=pair(n,k)
        H=pair(0,k)[0]
        assert ((A-H*B)*lcm(*range(1,n+1))).q==1
        assert lcm(*range(1,n+1))*(A/B).q*B.p%H.q==0
        assert X[0,0]==B
        d=gcd(*X.entries())
        while gcd(d,factorial(n))>1:
            d//=gcd(d,factorial(n))
        assert d==1
        rows.append((E*P).entries())
        P=M*P
        Y=vector(n,k+1)
        assert M*X==(k+1)*Y
        X=Y
    for i in range(1,len(rows)):
        for j in range(i+1,len(rows)):
            assert Mat([rows[0],rows[i],rows[j]]).det()>0


if __name__=='__main__':
    for n in range(1,41):
        check(n)
    print(40*105)
