from math import comb,factorial
from flint import fmpq as Q,fmpz_poly


def test(limit):
    W=[(-1)**i*Q.bernoulli(2*i+2) for i in range(limit)]
    P=fmpz_poly([1])
    for m in range(1,limit+1):
        P*=fmpz_poly([(m-1)**2,1])
        v=Q(1,2*m*(2*m+1)*comb(2*m,m))
        for l in [1,2]:
            a=sum(P[i+1]*W[i]*l**(2*i+2) for i in range(m))/factorial(2*m)
            assert a==(v if l==1 else 2*(m+1)*v)


if __name__=='__main__':
    test(128)
    print('256 derivative integrals verified')
