from math import gcd, lcm, ceil, log2
from flint import arb, ctx, fmpq
from verify_gamma_million_bessel import source


def check(s, bits, floor_gamma):
    m = 2**s
    d = m-1
    start = s+ceil(4*log2(s))
    mod = 2*lcm(*range(1,2*d+2))
    g = gcd(1+s,2*s)
    ctx.prec = mod.bit_length()+128
    delta = (arb.const_euler()*(mod//g)+arb(1)/2).floor().unique_fmpz()
    assert delta is not None
    def nearest(t):
        return (t*(mod//g)+(1<<(bits-1)))>>bits
    assert nearest(floor_gamma)==nearest(floor_gamma+1)==delta
    delta = nearest(floor_gamma)
    h = sum(fmpq(1,i) for i in range(1,m//2+1))
    a = (1-s)*(h+sum(fmpq(1,i) for i in range(m//2+1,m+1))-fmpq(1,2*m))+s*(h-fmpq(1,m))
    y = g*delta-mod*a
    assert y.q == 1 and y > 0
    target = int(y)
    b = 12
    weights = []
    divisors = [0]
    for j in range(1,d+1):
        if j >= start:
            assert mod%b==0
            weights.append((mod//b)*(1+s*(2*j+1)))
            divisors.append(gcd(divisors[-1],weights[-1]))
        b = b*2*(2*j+3)//j
    assert divisors[-1] == g
    rem = target
    coeffs = [0]*len(weights)
    for i in range(len(weights)-1,0,-1):
        den = divisors[i]//divisors[i+1]
        u = (rem//divisors[i+1])*pow(weights[i]//divisors[i+1],-1,den)%den
        coeffs[i] = u
        rem -= weights[i]*u
    coeffs[0],rem = divmod(rem,weights[0])
    assert rem==0 and min(coeffs)>=0 and coeffs[0]>0
    assert sum(w*u for w,u in zip(weights,coeffs))==target
    assert all(u<=j**10 for j,u in enumerate(coeffs,start))
    # C_j'(0) / z_j = 4(2j+1)/(j(1+s(2j+1)))
    assert 4*m*m*target < mod*s*start
    print(s,start,d,coeffs[0],sum(u>0 for u in coeffs))


if __name__ == "__main__":
    bits = 25000
    floor_gamma = source(bits)
    for s in range(8,14):
        check(s,bits,floor_gamma)
