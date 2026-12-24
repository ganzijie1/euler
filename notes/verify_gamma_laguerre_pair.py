from fractions import Fraction
from math import comb, factorial, gcd, lcm, log
from flint import fmpz_mat


def check(N,k,s):
    mat=[]
    for j in range(s+1,k):
        row=[Fraction(factorial(i)*comb(N,j+i),(j+i)*factorial(j+i)) for i in range(k+1)]
        d=lcm(*(v.denominator for v in row))
        mat.append([int(d*v) for v in row])
    M=fmpz_mat(mat)
    B,U=M.transpose().hnf(transform=True)
    assert B==U*M.transpose()
    r=M.rank()
    assert r==k-s-1
    K=fmpz_mat([[U[i,j] for j in range(k+1)] for i in range(r,k+1)]).lll()
    assert not any((K*M.transpose()).entries())
    def value(t):
        return sum(int(K[t,i])*factorial(i)*(-1)**i for i in range(k+1))
    g=gcd(*(value(t) for t in range(K.nrows())))
    assert g
    return K.nrows(),g,round(log(max(abs(int(v)) for v in K.entries()))/N,3)


if __name__=='__main__':
    for N in [60,90,120,150,180,210]:
        k=round(1.1*N/log(N))
        for s in [k//5,k//3]:
            print(N,k,s,*check(N,k,s),flush=True)
    for N,p in [(60,43),(90,67),(120,89),(150,113),(180,139),(210,167)]:
        k=N-p+1
        s=k//4
        dim,g,b=check(N,k,s)
        assert g%p and dim==s+2
        print(N,k,p,dim,g,b,flush=True)
