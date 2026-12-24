"""Finite lower bounds for d/gcd(d,lcm(1,...,N)) if gamma has denominator d."""
from flint import fmpz, ctx, arb
from verify_gamma_million import reduce_pair


def common(N):
    answer = fmpz(1)
    k = 1
    while 2**k <= N:
        x = int(N**(1/k))
        while x**k > N:
            x -= 1
        while (x+1)**k <= N:
            x += 1
        answer *= fmpz.primorial_ui(x)
        k += 1
    return answer


def certify(bits=33219682, source=None):
    ctx.prec = bits+150
    s = fmpz(1)<<bits
    h = (arb.const_euler()*s).floor().unique_fmpz() if source is None else source(bits)
    assert h is not None
    print("Euler bits and checksum", bits, h%1000000007, flush=True)
    for N in [23000000, 20000000, 12000000, 5000000]:
        B = common(N)
        hB = h*B % s
        assert hB+B < s
        drop = (bits-B.bit_length())//2
        assert drop > 250
        for guard in [100, 200, drop//2]:
            mat = reduce_pair(s, hB, drop-guard)
            pairs = []
            for a,b in [mat[:2],mat[2:]]:
                pairs.append((-a,b) if b>0 else (a,-b))
            pairs.sort(key=lambda pair: pair[0]*s-pair[1]*hB)
            (a,b),(c,d) = pairs
            if b>0 and d>0 and a*s<b*hB and (hB+B)*d<c*s:
                break
        assert b>0 and d>0
        assert a*s < b*hB and (hB+B)*d < c*s
        assert b*c-a*d==1
        print(N, B.bit_length(), B%1000000007, (b+d).bit_length()-1,
              (b+d)%1000000007, flush=True)


if __name__ == "__main__":
    certify()
