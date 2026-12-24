from fractions import Fraction as F


def v2(n):
    return (n & -n).bit_length()-1


H = [F(0)]
for i in range(1,4097):
    H.append(H[-1]+F(1,i))


def h(n):
    return H[n]-F(1,2*n)


def G(n):
    return 2*h(2*n)-h(n)


def verify():
    count = 0
    for k in range(0,9,2):
        c = [-k-3,3*k+8,-2*(k+2)]
        assert sum(c) == 1 and sum((k+i)*a for i,a in enumerate(c)) == 0
        assert -3*c[0]-c[1] == 1
        for n in range(1, min(32,4096//(4<<k))+1):
            m = n<<k
            Y = (k+3)*G(m)-(k+2)*G(2*m)
            assert Y == sum(a*h(m<<i) for i,a in enumerate(c))
            assert Y.denominator % 2 and v2(Y.numerator) == 2*k+1+2*v2(n)
            count += 1
    print(count, "dyadic projections passed")


if __name__ == "__main__":
    verify()
