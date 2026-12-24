from fractions import Fraction as Q
from math import comb
from flint import fmpz_mat


def test(d):
    def coefficient(r):
        return (-1)**(r+1)*sum((-1)**k*comb(d+1,k)*(r-2*k)**d
                               for k in range(r//2+1))
    a = [coefficient(i+1) for i in range(2*d+1)]
    assert a == a[::-1]
    assert a[3]-a[1]-a[1]**2-a[1]*a[2] == 2**d*(3**d+1-2**(d+1))
    for r in range(d+3):
        assert (sum(c*i**r for i,c in enumerate(a))==0)==(r<d+2)
    rows = []
    for k in [1,2,3,4,6,12]:
        for i in range(1,2*k,2):
            row = [0]*24
            for r,c in enumerate(a):
                pos = (12//k)*(i+r)
                if pos<=24:
                    row[pos-1] = c
            rows.append(row)
    assert fmpz_mat(rows).rank()==24
    # Verify the parity obstruction directly on grids with mixed denominators.
    for k in range(1,21):
        for t in (2,4,6):
            for i in range(1,t*k+1,2):
                total = 0
                for r,c in enumerate(a):
                    if i+r==t*k:
                        total += c
                    elif i+r<t*k and (i+r)%(2*(k & -k)):
                        total += c*2**d
                assert total % 2**(d+1)==0
    harmonics=[Q()]
    for i in range(1,2*(d+17)+1):
        harmonics.append(harmonics[-1]+Q(1,i))
    def h(i):
        return harmonics[i]-Q(1,2*i)
    for j in range(1,17):
        lhs = 2**d*sum((-1)**(d+1-k)*comb(d+1,k)*(j+k)**d*
                       (h(2*j+2*k)-h(j+k)) for k in range(d+2))
        rhs = sum(Q(c,2*j+r+1) for r,c in enumerate(a))
        assert lhs==rhs


if __name__=='__main__':
    for d in range(2,82,2):
        test(d)
    print('40 orders, 640 rational identities, 40 rank tests passed')
