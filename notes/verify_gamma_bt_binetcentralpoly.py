from fractions import Fraction as F
from math import comb


def v2(n):
    return (n & -n).bit_length()-1


def check(terms, degree, Y):
    # terms is the coefficient vector of P(X).
    c = [0]*(degree+1)
    for j, a in enumerate(terms):
        for n in range(j+1):
            c[n] += a*16**(degree-j)*(-1)**n*comb(2*j,j+n)
    assert c[0]+2*sum(c[1:]) == 0
    S = -2*sum(c[j]*Y[j] for j in range(1,degree+1))
    assert S > 0 and S.denominator % 2
    assert v2(S.numerator) >= 4*degree-2*(2*degree).bit_length()
    beta = sum(F(a,2*j*comb(2*j,j)) for j,a in enumerate(terms) if j)
    assert S == 16**degree*beta


if __name__ == "__main__":
    Y = [F(0)]
    for j in range(1,501):
        Y.append(Y[-1]+F(2,2*j-1))
    for j in range(1,41):
        check([0]*j+[1],j,Y)
    coeffs = [0]*360+[1]
    for k in [4]*74+[5]*66:
        coeffs = [a-k*b for a,b in zip(coeffs+[0],[0]+coeffs)]
    check(coeffs,500,Y)
    print("40 monomials and the degree-500 polynomial passed")
