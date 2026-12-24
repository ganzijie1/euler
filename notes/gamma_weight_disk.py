"""Weighted coefficient norm for the first 1000 harmonic intervals."""
from flint import arb, acb, ctx


def check():
    with ctx.workprec(256):
        g = (arb.const_euler()-1).exp()
        radius = arb(51)/50
        degree = 44
        h = [arb(-1).exp()]
        fact = 2
        for j in range(1, degree+1):
            h.append(arb(1)/fact-h[-1])
            fact *= j+2
        coeff = [arb(0)]*(degree+1)
        total = harmonic = arb(0)
        for n in range(1, 1001):
            x = radius/n
            total += (radius*harmonic).exp()*((x.exp()-1)/x-1+arb(-1).exp())/(1+x)/n**2
            power = arb(1)
            for j in range(degree+1):
                for k in range(degree+1-j):
                    coeff[j+k] += power*h[k]/n**(k+2)
                power *= harmonic/(j+1)
            harmonic += arb(1)/n
        integral = g*((radius-1)*harmonic).expm1()/(radius-1)
        norm = arb(0)
        correction = []
        tail = (-harmonic).exp()
        partial = tail
        for j, c in enumerate(coeff):
            a = g*(1-partial)
            if j < 12:
                correction.append(c-a)
            else:
                norm += abs(c-a)*radius**j
            total -= c*radius**j
            integral -= a*radius**j
            tail *= harmonic/(j+1)
            partial += tail
        assert norm + total + integral < arb(1)/100
        # Enclose the full homotopy on the boundary.
        for i in range(1024):
            theta = arb(2*i+1, 1)*arb.pi()/1024
            z = radius*acb(theta.cos(), theta.sin())
            poly = acb(0)
            for c in reversed(correction):
                poly = poly*z+c
            for j in range(16):
                t = arb(2*j+1, 1)/32
                assert abs(1-z+g*z*z+t*(1-z)*z*z*poly) > arb(1)/10
        print("Finite tail below 0.01; homotopy modulus above 0.1")


if __name__ == "__main__":
    check()
