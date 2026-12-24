"""Certify denominator bounds for every cutoff by 2D integer reduction."""
from flint import fmpz
from check_gamma_two_scale import means


def shortest_squared(r, modulus):
    u, v = (modulus, fmpz(0)), (r, fmpz(1))
    def norm(x):
        return x[0]**2+x[1]**2
    while True:
        if norm(u) > norm(v):
            u, v = v, u
        d = norm(u)
        dot = u[0]*v[0]+u[1]*v[1]
        if 2*abs(dot) <= d:
            assert abs(u[0]*v[1]-u[1]*v[0]) == modulus
            return d
        q = (2*dot+d)//(2*d)
        v = v[0]-q*u[0], v[1]-q*u[1]


def certify(k):
    m = 1 << k
    power = 8*m*(k-1)-k-5
    modulus = fmpz(1) << power
    a = next(means(m, 4*m, 4*m))
    b = next(means(2*m, 8*m, 8*m))
    z = (k+1)*a-k*b
    r = z.p*pow(z.q, -1, modulus) % modulus
    assert (r*z.q-z.p) % modulus == 0
    d = shortest_squared(r, modulus)
    # |T| <= (2k+1) H_(9m) <= (2k+1)(k+5)
    bound = (d//(1+((2*k+1)*(k+5))**2)).isqrt()
    print(k, power, bound.bit_length()-1, 6*m, flush=True)
    if k >= 3:
        assert bound > 1 << (6*m)


if __name__ == '__main__':
    for k in range(2, 10):
        certify(k)
