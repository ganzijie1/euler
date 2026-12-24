from math import lcm, gcd, log
from flint import fmpz, fmpq


def run(limit):
    e,h,m,d = fmpz(1), fmpq(0),1,fmpz(0)
    loss = []
    for n in range(1,limit+1):
        m = lcm(m,n)
        d,e = n*d+e,n*e+1
        h += fmpq(1,n)
        shift = e*h-d
        if n<=100:
            assert shift==sum(fmpz.fac_ui(n)//fmpz.fac_ui(j)*fmpq.harmonic(j)
                              for j in range(1,n+1))
        assert int(shift.q)==int(h.q)//gcd(int(e%h.q),int(h.q))
        loss.append(log(m//int(shift.q)))
        if n>=64 and not n&(n-1):
            block = loss[n//2:]
            print(n, max(block), sum(x>n/20 for x in block))


if __name__=='__main__':
    run(4096)
