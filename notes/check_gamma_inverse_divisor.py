from math import prod, lcm, gcd, comb
from itertools import combinations
from sympy import factorint
from fractions import Fraction as F
from check_gamma_inverse_one_repair import run


def basis(d,D):
    n=2*d-1
    values=[]
    for a in range(1,6*d+2):
        v=sum(F((-1)**(n-j+1)*comb(n,j)*((a+j)*(a+j+1))**(d-1),4*(2*(a+j)+1)) for j in range(n+1))
        values.append(v)
    power=2**max(5,d.bit_length()+1,factorint(D).get(2,0))
    a=power//2-d
    g=F()
    v=F()
    for j in range(d+2):
        i=a+j
        v+=(-1)**(d+1-j)*comb(d+1,j)*i**d*g
        g-=F(1,4*i*(i+1)*(2*i+1))
    values.append(v)
    K=lcm(D,*(v.denominator for v in values))
    assert K//D%gcd(*(int(v*K) for v in values))==0


def test(d):
    _,a,lo,hi=run(d)
    A,D=a.numerator,a.denominator
    basis(d,D)
    primes=[int(p) for p in factorint(D) if p>5]
    # Explicit direction-preserving rounding budget.
    lim=min(abs(lo-a),abs(hi-a))*D*F(4,9)
    best=1
    for size in range(1,min(8,len(primes))+1):
        for group in combinations(primes,size):
            v=prod(group)
            if v>best and min(A%v,(-A)%v)<lim:
                best=v
    R=F((A+best//2)//best,D//best)
    assert abs(R-a)*D<lim
    assert (lo-R)*(hi-R)>0 and (lo-R)*(lo-a)>0
    lower=min(abs(lo-R),abs(hi-R))*R.denominator
    upper=max(abs(lo-R),abs(hi-R))*R.denominator
    assert upper-lower<F(1,10**70)
    print('removed',best,'fraction',R,'product',float(lower),flush=True)


if __name__=='__main__':
    for d in (4,6,8,10,12):
        test(d)
