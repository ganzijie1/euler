from math import log
from flint import fmpq as Q
import mpmath as mp
from verify_gamma_quantum_bessel_shell_zeta import v


def rationals(max_k):
    value = Q(0)
    start = 1
    for k in range(max_k+2):
        for j in range(start,3**(k+1),3):
            value += Q(1,j)+Q(1,j+1)
        start = 3**(k+1)+1
        yield value


if __name__ == "__main__":
    mp.mp.dps=44
    values = list(rationals(8))
    for k in range(1,9):
        n = 3**k
        q = Q(3,4)*((2*k+5)*values[k]-(2*k+3)*values[k+1])
        real = (mp.mpf(int(q.p))/int(q.q)-mp.euler)*324*n*n/(8*k+21)
        p_limit = 4*q/(27*(16*k+22)*n*n)
        f2 = sum(Q(1,j*j) for j in range(1,n) if j%3)
        order = v(p_limit-f2/(2*n),3)
        assert abs(real-1)<1/(n*n)
        assert order >= k-1
        print(k,mp.nstr(real,12),order,log(int(q.q))/n,flush=True)
