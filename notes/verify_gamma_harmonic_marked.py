from flint import arb, ctx, fmpq
from math import comb


def coeff(j):
    b = fmpq.bernoulli
    poly = sum(comb(j, i)*2**(j-i)*3**i*b(i) for i in range(j+1))
    return (-1)**(j+1)*(3*(b(j)+(j == 1))-poly)/(2*j)


ctx.prec = 4096
coeffs = [None]+[coeff(i) for i in range(1, 513)]
for k in (1, 2, 3, 4, 5, 6):
    n = 4**k
    rat = sum(fmpq(3, 2*j) for j in range(1, n+1) if j % 3)
    target = arb(n).log()+arb.const_euler()+arb(3).log()/2
    best, order = 0, 0
    for h in range(1, min(4*n, 512)+1):
        rat -= coeffs[h]/n**h
        if h % 2:
            continue
        err = (-1)**(h//2+1)*(arb(rat)-target)
        assert err > 0, (n, h, err)
        q = int(rat.q)
        assert (q & -q).bit_length()-1 == h*2*k+(h & -h).bit_length()
        score = float(-err.log()/arb(2*q).log())
        if score > best:
            best, order = score, h
    print(n, order, best)
