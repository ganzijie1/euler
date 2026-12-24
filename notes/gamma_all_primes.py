"""Certify simultaneous failure of all prime tests on a consecutive interval."""
from flint import arb, ctx, fmpz


def certify(limit=15):
    if not __debug__:
        raise RuntimeError("Assertions required")
    ctx.prec = limit*(1 << limit)+128
    gamma = arb.const_euler()
    for k in range(1, limit+1):
        n = 1 << k
        y = 4*n*k
        fact = fmpz.fac_ui(n)
        value = fact*gamma
        frac = value-value.floor().unique_fmpz()
        # C_n >= (n+1)^n; use a coarser threshold at large n.
        assert frac > arb(1)/(n+1)**min(n, 8)
        assert 1-frac > arb(4)*fact/(1 << y)
        print(n, float(frac))
    scale = fmpz(1) << (ctx.prec-32)
    r = (gamma*scale).floor().unique_fmpz()
    fact = fmpz(1)
    guard = scale >> 24
    for n in range(2, (1 << limit)+1):
        fact *= n
        r = (r*n) % scale
        if n < 16:
            assert r*(n+1)**min(n, 8) > scale
            y = 4*n*(n.bit_length()-1)
            assert ((scale-r-fact) << y) > 4*fact*scale
        else:
            assert guard < r and r+fact < scale-guard, n
    print("Consecutive interval certified:", 2, 1 << limit)


def blocks(limit=17):
    if not __debug__:
        raise RuntimeError("Assertions required")
    ctx.prec = limit*(1 << limit)+128
    gamma = arb.const_euler()
    for k in range(2, limit+1):
        m = 1 << k
        value = fmpz.fac_ui(m)*gamma
        frac = value-value.floor().unique_fmpz()
        assert min(frac,1-frac)*(m+1)*(m+2) > 1, m
    print("Endpoint blocks certified:", 3, 1 << limit)


if __name__ == "__main__":
    certify()
    blocks()
