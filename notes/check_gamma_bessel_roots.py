"""Exact nonvanishing modulo a prime for the six formal roots."""
from math import factorial
from flint import nmod_poly, fmpz_poly, fmpq as Q
from check_gamma_bessel_period import pair


def verify_coefficients(n):
    polynomial = fmpz_poly([])
    basis = fmpz_poly([1])
    for z in range(1,2*n+2):
        coefficient,rem = divmod(pair(n,z)[0]-polynomial(z),basis(z))
        assert rem==0
        polynomial += basis*coefficient
        basis *= fmpz_poly([-z,1])
    r,h=[Q(1)],[Q(0)]
    for j in range(n-1):
        r.append(r[-1]*Q(n-j,(2*n-j)*(j+1))**2)
        h.append(h[-1]+Q(1,2*n-j)-Q(1,n-j)-Q(1,j+1))
    for l in range(n):
        v=sum(r[d]*r[e]*(1+(d-e)*(h[d]-h[e]))/factorial(l-d-e)**2
              for d in range(l+1) for e in range(l-d+1))
        assert v==Q(polynomial[l],polynomial[0])


def root(i, order=15, prime=1000003):
    def poly(*a):
        return nmod_poly(list(a),prime)
    t = poly(0,1)
    one = poly(1)
    def inv(p):
        return p.inverse_series_trunc(order+1)
    def logterm(a,b):
        if a==0:
            return poly(pow(b,-1,prime))
        return t*inv(poly(a,b))
    def ratio(j):
        num = den = one
        zeros = 0
        h = poly()
        for l in range(j):
            h += logterm(2*i-l,2)-logterm(i-l,1)-t*pow(l+1,-1,prime)
            if i==l:
                zeros += 1
            else:
                num *= poly(i-l,1)
            den *= l+1
            if 2*i==l:
                zeros -= 1
                den *= 2
            else:
                den *= poly(2*i-l,2)
        return (num*inv(den)*t**zeros).pow_trunc(2,order+1),h
    r,h = zip(*(ratio(j) for j in range(order+1)))
    coeff = [sum((r[d]*r[j-d]*(t+(2*d-j)*(h[d]-h[j-d]))
                 for d in range(j+1)),poly()).truncate(order+1)
             for j in range(order+1)]
    assert coeff[0]==t
    z = t
    y = poly()
    for j in range(1,order+1):
        y = -sum((z**l*coeff[l].compose_mod(y,z**(j+1))
                  for l in range(1,j+1)),poly()).truncate(j+1)
    return [int(y[j]) for j in range(1,order+1)]


if __name__ == '__main__':
    for n in [4,8,15,25]:
        verify_coefficients(n)
    for i in range(11):
        a = root(i)
        print(i,a[10])
        if i<=5:
            assert a[10]
        else:
            assert not any(a[:11])
