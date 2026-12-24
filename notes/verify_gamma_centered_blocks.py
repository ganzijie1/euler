"""Check all the centered approximation windows using integer endpoint tests."""
from verify_gamma_power_bound import common, arb, ctx, fmpz


def certify():
    ctx.prec = 33219832
    s = fmpz(1) << 33219682
    h = (arb.const_euler()*s).floor().unique_fmpz()
    assert h is not None
    print("checksum", h%1000000007, flush=True)
    a = 1000
    for b in [1400,2000,3000,4500,6700,10000,15000,22000,33000,49000,
              73000,109000,163000,244000,365000,546000,819000,1228000,
              1840000,2760000,4140000,6200000,9300000,11500000]:
        L = common(2*b)
        m = common(2*a)
        v = h*L % s
        assert min(v, s-v-L) > s >> 20
        assert m*m > L*b**4*(1 << 26)
        print(a, b, int(min(v, s-v-L)*1000000//s), flush=True)
        a = b+1


if __name__ == "__main__":
    certify()
