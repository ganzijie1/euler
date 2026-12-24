"""Enclose real cutoff zeros using Arb. No rationality assumption."""
from math import factorial
from flint import arb, arb_series, ctx


def run(top=60):
    with ctx.workprec(1024):
        ctx.cap = top+1
        terms = [0, arb.const_euler()] + [arb(k).zeta()/k for k in range(2, top+1)]
        full = arb_series(terms, prec=top+1).exp()
        assert full.prec == top+1
        for j in range(6, top+1, 2):
            def summand(a):
                return arb((-1)**(a-1))/(factorial(a)*a**j)
            finite = sum(summand(a) for a in range(1, j+1))
            tail = sum(summand(a) for a in range(j+1, 201))
            delta = full[j]-finite-tail+arb(0, abs(summand(201)))
            assert delta > 0
            center = full[j-2]/(2*delta)-arb(5)/12

            def scaled(m):
                coeff = terms[:2]+[terms[k]-arb(k).zeta(m+1)/k for k in range(2, j+1)]
                t = arb_series(coeff, prec=j+1).exp()
                assert t.prec == j+1
                return (t[j]-finite)/delta**2

            left, right = scaled(center-arb(1)/3), scaled(center+arb(1)/3)
            assert left < -arb(1)/2 and right > arb(1)/2, (j, left, right)
            nearest = (center+arb(1)/2).floor().unique_fmpz()
            assert nearest is not None
            val = scaled(arb(nearest))
            assert abs(val) > arb('0.00001')
            print(j, left.str(7), right.str(7), val.str(7))


if __name__ == '__main__':
    run()
