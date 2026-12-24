from fractions import Fraction as Q
from flint import fmpq_series, ctx

ctx.cap = 290


def log_derivative(a,p):
    v = [Q(1)]
    for n in range(1,ctx.cap):
        v.append(v[-1]*Q((p*n-a)*(p*(n-1)+a),n*n))
    from flint import fmpq
    F = fmpq_series([fmpq(x.numerator,x.denominator) for x in v])
    return (F*F*fmpq_series([1,-p*p])).inv()-1


def valuation(x,p):
    m = int(x.numerator)
    n = int(x.denominator)
    if not m:
        return 10**6
    v = 0
    while m%p == 0:
        m //= p
        v += 1
    while n%p == 0:
        n //= p
        v -= 1
    return v


count = 0
sharp = 0
for p in (5,7,11,13):
    h = (p-1)//2
    terms = [log_derivative(a,p) for a in range(1,h+1)]
    cases = [([1]*h,0,0)]
    for t in [0,1]:
        cases.append(([1+p**t]+[1]*(h-1),1,t))
    if h > 2:
        cases.append(([4,-1]+[0]*(h-2),2,0))
    for weights,d,t in cases:
        H = sum(b*x for b,x in zip(weights,terms))
        for sign in (1,-1):
            Y = fmpq_series([0]+[sign*H[i]/i for i in range(1,ctx.cap)]).exp()
            r = Q(p-2*d, d*p**(t+1)*(p-1)) if d else Q(0)
            hits = set()
            i = d*p**(t+1)
            while i and i < ctx.cap:
                hits.add(i)
                i *= p
            for j in range(1,ctx.cap):
                w = valuation(Y[j],p)+j*(Q(1,h)+r)
                assert w >= min(j*r,Q(1,p-1)), (weights,j,w)
                if j in hits:
                    assert w == Q(1,p-1), (weights,j,w)
                    sharp += 1
                count += 1
print(count, 'coefficients checked,', sharp, 'predicted equalities')

