from math import comb, lcm
from flint import fmpq as Q, arb, ctx


def moments(u, t):
    values = [1]
    for r in range(1, t):
        values.append((u+1)**r + sum(comb(r,i)*v for i,v in enumerate(values)))
    return values


def compute(d, L):
    h = d.bit_length()-1
    n = 1 << h
    c = 1 << (d-1).bit_length()
    t = c//2
    b = d + t*(c.bit_length()-1)
    tail = 0
    for m in moments(d-c,t):
        tail = -c*tail + m
    T = sum(Q(1,j<<j) for j in range(1,d+1)) - Q(tail,1<<b)
    X = sum(Q(1,j) for j in range(1,n+1)) - Q(1,2*n)
    X += sum(Q.bernoulli(m)/(m*n**m) for m in range(2,d//2+1,2))
    Y = L*(X-h*T)
    A = Y*(1<<b)
    assert A.denominator == 1
    return int(A.numerator), b, Y, T


def check(limit=256):
    ctx.prec = 6*limit
    L = 1
    misses, total = [], 0
    for d in range(1,limit+1):
        p = lcm(L,d)//L
        L *= p
        if p == 1 or d < 8:
            continue
        A,b,Y,T = compute(d,L)
        J = (A+(1<<(b-1)))>>b
        assert 0 < arb(2).log()-arb(T)
        assert abs(arb(Y)-L*arb.const_euler()) < arb(2)**(-d//3)
        assert abs(J-L*arb.const_euler()) < arb(1)/2
        if p != 2:
            assert (A + (L//d)*((d.bit_length()-1)<<(b-d)))%p == 0
        if J%p == 0:
            misses.append(d)
        total += 1
    print(total, "prime powers checked. Divisible at", misses)


if __name__ == "__main__":
    check()
