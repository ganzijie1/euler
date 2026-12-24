"""First and higher residue derivation checks on products of germs."""
from flint import ctx, fmpq, fmpq_series, fmpq_mat
from math import factorial
from fractions import Fraction
from sympy import primerange


def verify(actual, expected, p, h, width):
    assert actual.prec >= h*p+width and expected.prec >= width
    for j in range(width):
        diff = actual[h*p+j]*p**(h+1)-expected[j]
        assert int(diff.numer())%p == 0, (p,h,j)
    return width


def run():
    ctx.cap = 131
    x = fmpq_series([0,1])
    def ein(rate):
        return fmpq_series([0]+[fmpq((-1)**(k-1)*rate**k,k*factorial(k))
                               for k in range(1,ctx.cap)])
    inv = (x*(-ein(1)).exp()).reversion()
    a = inv(x*(-x/2).exp())
    b = inv(2*x+x**2)
    u, v = a.exp(), b.exp()
    forms = [(a,-a*u),(u,-a*u*u),(b,-2*b*v),(v,-2*b*v*v),
             (x.exp()*a*b*u,x.exp()*(-a*u*b*u-2*a*b*v*u-a*a*u*u*b))]
    rates = (1,2,4,5)
    mat = fmpq_mat([[s**h for s in rates] for h in range(1,5)]).inv()
    base = [ein(s) for s in rates]
    linear = [sum(mat[j,i]*base[j] for j in range(4)) for i in range(4)]
    for i in range(4):
        for h in range(1,5):
            assert sum(mat[j,i]*s**h for j,s in enumerate(rates)) == int(i+1 == h)
    trials = 0
    for p in primerange(11,31):
        for original, image in forms:
            trials += verify(original,image,p,1,7)
        for h in range(1,5):
            g = sum(linear[h-1:])
            product = (g+1)**2*x.exp()
            image = -2*(g+1)*x.exp()/(h*factorial(h))
            trials += verify(product,image,p,h,7)
    print('transfer checks',trials)
    ctx.cap = 271
    x = fmpq_series([0,1])
    levels = []
    for m in (1,2,3,4,5):
        rates = list(range(1,4 if m<4 else 3))
        mat = fmpq_mat([[s**h for s in rates] for h in range(1,len(rates)+1)]).inv()
        base = [ein(s)(x**m) for s in rates]
        for i in range(len(rates)):
            h = i+1
            u = sum(mat[j,i]*base[j] for j in range(len(rates)))
            levels.append((-Fraction(h+1,m*h),m*h,h,u))
    levels.sort(key=lambda item:item[:2])
    checks = 0
    for i, (_,block,h,_) in enumerate(levels):
        g = 1+sum(entry[3] for entry in levels[i:])
        f = (1+x+x*x)*g**3
        image = -3*(1+x+x*x)*g**2/(h*factorial(h))
        for p in [13,17,19,23]:
            for j in range(6):
                diff = p**(h+1)*f[block*p+j]-image[j]
                assert int(diff.numer())%p == 0, (block,h,p,j)
                checks += 1
    print('power substitution checks',checks)


if __name__ == '__main__':
    run()
