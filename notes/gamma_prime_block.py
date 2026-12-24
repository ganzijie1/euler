"""Exact arithmetic inputs for the finite two-prime block."""
from notes.gamma_laguerre_interval import dyadic


def check():
    lo,hi = dyadic(9)
    z = lo.limit_denominator(10**160)
    assert 10**159 <= z.denominator <= 10**160
    assert max(abs(lo-z),abs(hi-z))*10**312 < 1
    values = [n-n//2-n//3-n//5+n//30 for n in range(30)]
    assert set(values)=={0,1} and values[1:6]==[1]*5
    print(z.denominator)


if __name__ == '__main__':
    check()
