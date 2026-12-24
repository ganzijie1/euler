"""Check variable-parameter determinants and reduced denominators."""
from check_gamma_bessel_period import Q, pair, direct


def lower(n,y):
    d,b = pair(n,y*y)
    h = sum(Q(1,i) for i in range(1,n+1))
    return 2*h+Q(b,2*d)


def combined(k,n):
    x = 2**k
    return (k+1)*lower(n,x)-k*lower(n,2*x)


if __name__ == '__main__':
    for z in [1,4,16]:
        for n in range(1,9):
            assert pair(n,z)==direct(n,z)
    for k in range(1,7):
        x = 2**k
        vals = [combined(k,n) for n in range(3*x,3*x+6)]
        assert all(a>b for a,b in zip(vals,vals[1:]))
        assert all(v.q>2**(7*x) for v in vals)
        print(k, min(int(v.q).bit_length() for v in vals))
