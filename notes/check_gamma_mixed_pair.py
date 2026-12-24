"""Check the two signed Hankel determinants at sizes twice a prime."""
from flint import fmpz_mat


def moments(n, a, b):
    low, high = [], []
    f, t = 1, 0
    for j in range(n):
        z = b*(f*f+t)+a*f
        low.append(z)
        f *= j+1
        t = (j+1)*t+f//(j+1)
        high.append(32*b*(f*f+4**(j+2)*f)-z)
    return low, high


def det(seq, n):
    return fmpz_mat([seq[i:i+n] for i in range(n)]).det()


if __name__ == '__main__':
    for a,b in [(0,1),(1,2),(4,7),(577,1000)]:
        low, high = moments(124,a,b)
        for p in [2,3,5,7,11,13,17,19,23,29,31]:
            for seq in (low, high):
                assert (det(seq,2*p)+b**(2*p))%p == 0
                assert all(x%p == 0 for x in seq[2*p:])
        print(a,b,'verified')
