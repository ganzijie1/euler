"""Test the dyadic projection with rigorously enclosed integer sums."""
from fractions import Fraction as F


def floor_sum(n, m, a, b):
    answer = 0
    while True:
        h, a = divmod(a, m)
        answer += h*n*(n-1)//2
        h, b = divmod(b, m)
        answer += h*n
        if a*n+b < m:
            return answer
        n,b = divmod(a*n+b,m)
        m,a = a,m


def successes(num, den, q, bound, sign):
    a, b, m = 5*q*num, 5*(q+1)*num, 5*q*den
    c = 2*den + sign*5*(1+q*bound)
    assert 0<c<m//2
    return floor_sum(bound,m,a,b+c)-floor_sum(bound,m,a,b-c-1)


def verify(last=18):
    z = 1 << (8*last+80)
    g, total = [], 0
    for i in range(last+6):
        start = 1 if i==0 else 2**(i-1)+1
        total += sum((2*z)//(2*j-1) for j in range(start,2**i+1))
        g.append(total)
    weights = [1,-40,528,-2560,4096]
    assert sum(weights) == 2025
    for k in range(2,last+1,2):
        q = 2**(2*k+1)
        v = sum(c*((k+i+3)*g[k+i]-(k+i+2)*g[k+i+1])
                for i,c in enumerate(weights))
        prec = 2025*z
        err = sum(abs(c)*(3*(k+i)+7)*2**(k+i) for i,c in enumerate(weights))
        # Total error in V is below 1/den with this fixed denominator.
        den = 1 << (5*last+20)
        num = round(F(v*den,prec))
        assert abs(num*prec-v*den)+err*den < prec
        count = successes(num,den,q,384*q,-1)
        assert count == successes(num,den,q,384*q,1)
        if k <= 4:
            assert count == sum(5*abs((1+q*t)*num-round(F((1+q*t)*num,q*den))*q*den)
                                <= 2*den for t in range(1,384*q+1))
        print(k,count)


if __name__ == "__main__":
    verify()
