"""Exact leading principal minors for a shifted harmonic Hankel pencil."""
from flint import fmpz, fmpz_mat


def moments(a,b,n):
    r = fmpz(1)
    h = fmpz(0)
    for k in range(2*n+1):
        if k:
            h = k*h+r
            r *= k
        yield b*(r+k*h)-a*k*r


def minors(values,n):
    row = values
    prev = None
    d = fmpz(1)
    for j in range(n+1):
        dn = row[j]
        yield dn
        if dn<=0 or j==n:
            return
        new = [fmpz(0)]*(j+1)
        for k in range(j+1,2*n-j):
            numerator = dn*row[k+1]-row[j+1]*row[k]
            if j:
                numerator = numerator*d + dn*(prev[j]*row[k]-dn*prev[k])
            denominator = d*d if j else d
            q, rem = divmod(numerator,denominator)
            assert not rem
            new.append(q)
        prev, row = row,new
        d = dn


def test():
    count = 0
    for b in range(1,15):
        for a in range(-b,2*b+1):
            values = list(moments(a,b,12))
            for j,d in enumerate(minors(values,12)):
                assert d == fmpz_mat([values[i:i+j+1] for i in range(j+1)]).det()
                count += 1
    print(count, "principal minors verified")


if __name__ == "__main__":
    test()
    for a,b in [(0,1),(1,1),(1,3),(2,5),(4,5)]:
        n = 130
        j,d = list(enumerate(minors(list(moments(a,b,n)),n)))[-1]
        print(a,b,j,d.sign() if hasattr(d, 'sign') else int(d>0)-int(d<0))
