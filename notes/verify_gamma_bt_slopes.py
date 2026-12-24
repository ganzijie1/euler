from fractions import Fraction as F
from math import lcm,isqrt
from verify_gamma_dickmanrecipbinet import interpolant,value


def check(limit):
    prod = [1]
    den = raw = 1
    small = [p for p in range(3,limit+1,2)
             if all(p%j for j in range(2,isqrt(p)+1))]
    orders = {p:next(j for j in range(1,p) if pow(4,j,p)==1) for p in small}
    row = interpolant(1)
    previous = 0
    for n in range(1,limit+1):
        prod = [a-n*n*b for a,b in zip(prod+[0],[0]+prod)]
        slope = -sum(F(c*4**j,4**j-1) for j,c in enumerate(prod) if j)
        assert slope>previous
        previous = slope
        den = lcm(den,slope.denominator)
        raw = lcm(raw,4**n-1)
        loss = 1
        for p,d in orders.items():
            k = d
            while k*p<=n:
                k *= p
            if n-n//p<k<=n:
                loss *= p
        assert den*loss==raw,n
        if n<=32:
            nxt = interpolant(n+1)
            assert value(nxt,0)-value(row,0)==slope*(row[0]-nxt[0])
            row = nxt
    print(limit,den.bit_length(),raw//den)


if __name__=="__main__":
    check(128)
