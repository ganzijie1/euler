from math import isqrt,lcm
from flint import fmpq,arb,ctx


def check(k):
    m = 1 << k
    s = m//2-1
    r = isqrt(2*m-1)+1
    w = lcm(*range(1,m+1))*lcm(*range(1,r+1))
    a = 0
    for j in range(1,s+1):
        c = w*(k*4**j-k+1)*fmpq.bernoulli(2*j)/(2*j)
        assert c.q == 1
        a = (a << (2*k))+int(c.p)
    e = 2*k*s
    rem = a % (1<<e)
    assert (rem & -rem).bit_length()-1 == k+r.bit_length()-3+((k-1)&(1-k)).bit_length()-1
    assert rem.bit_length() > e-3*m//2
    ctx.prec = 4*m+100
    h = sum((fmpq(1,j) for j in range(1,m+1)),fmpq(0))
    half = sum((fmpq(1,j) for j in range(1,m//2+1)),fmpq(0))
    val = k*half-(k-1)*h-fmpq(k+1,2*m)+fmpq(a,w<<e)
    err = arb(val)-arb.const_euler()
    bound = (k*2**m-k+1)*abs(fmpq.bernoulli(m))/m**(m+1)
    assert err>0 and err<arb(bound)
    print(k, e-rem.bit_length(), float(-err.log()/m))


def jump(limit):
    ctx.prec = 4*limit
    w = 210
    prev = 0
    total = hits = exact = 0
    for d in range(2,limit+1):
        next_w = lcm(w//210,d)*210
        p = next_w//w
        n = d-1
        if p>1 and n>=16:
            k = n.bit_length()-1
            m = 1<<k
            if prev!=m:
                s = (9*m//20-1)//2*2+1
                a = 0
                for j in range(1,s+1):
                    c = w*(k*4**j-k+1)*fmpq.bernoulli(2*j)/(2*j)
                    assert c.q==1
                    a = (a<<(2*k))+int(c.p)
                e = 2*k*s
                base = w
                prev = m
            rem = (a*(w//base))%(1<<e)
            diff = arb(fmpq(rem,1<<e))-w*arb.const_euler()
            err = diff-diff.floor()
            assert err>0 and err<w*arb((k*4**(s+1)-k+1)*abs(fmpq.bernoulli(2*s+2))/(2*s+2)/m**(2*s+2))
            total += 1
            hits += (rem<<(p-1).bit_length())>=1<<e
            exact += p*rem>=1<<e
        w = next_w
    print('prime powers, prefix, exact',total,hits,exact)


if __name__ == '__main__':
    for index in range(4,13):
        check(index)
    jump(4096)
