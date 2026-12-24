"""Certify finite signed filter boxes using an exact lattice bound."""
from math import comb, factorial, gcd, isqrt, lcm
from flint import arb, ctx, fmpq, fmpq_poly, fmpz_mat
from sympy import primerange
from gamma_pade_trial import comparison


def forms(k, d):
    n = 2**k
    h = 2*n-1
    z = -n*n
    harmonic = sum(fmpq(1 if i<=n else -k,i) for i in range(1,2*n+1))-fmpq(k+2,4*n)
    for j in range(h,h+d+1):
        poly = sum(comparison(i+j)*fmpq((-1)**j*comb(h,i)*16**(i+j),
                                         factorial(2*(i+j)+1)) for i in range(h+1))
        c = poly(z)
        quotient,rem = divmod(c-poly,fmpq_poly([-z,1]))
        assert not rem and c == -fmpq(2**(4*n-3),n)
        b = c*harmonic+sum(v*abs(fmpq.bernoulli(2*i))/(2*i)*(k+1-fmpq(k,4**i))
                           for i,v in enumerate(quotient.coeffs(),1))
        yield c,b


def parity_controls():
    """Two target levels with matching 2-adic data and opposite parity."""
    k, bits = 6, 256
    n = 2**k
    t = 8*n-3
    c, b = next(forms(k, 0))
    u = fmpq(k+2, 16*n*n*4**(2*n-1))
    m = 1
    for p in primerange(isqrt(t)+1, t+1):
        a, rem = divmod(t, p)
        if a % 2 == 0 and rem < p-a:
            m *= p**a
    step = fmpq(2**bits, m)
    assert step < u/4
    for parity in (0, 1):
        target = c*fmpq(3, 5)+fmpq(parity, factorial(k))
        shift = ((target-b-u/2)/step).floor()*step
        y = b+shift
        assert y.denom() == b.denom() and u/2 <= target-y < 3*u/4
        assert int(shift.numer()) % 2**bits == 0 and int(shift.denom()) % 2
        rounded = int((factorial(k)*y+fmpq(1, 2)).floor())
        assert rounded % 2 == parity
        print(m.bit_length(), bits, rounded % 2)


def carry_test(last=6):
    """Test divisibility of the nearest integer using rational data only."""
    def v2(value):
        value = abs(int(value))
        assert value
        return (value & -value).bit_length()-1

    previous = None
    for k in range(1, last+1):
        c, b = next(forms(k, 0))
        x = factorial(k)*b
        a, d = int(x.numer()), int(x.denom())
        assert v2(a)-v2(d) == v2(k)-k.bit_count()-2
        unit = b*2**(k+2)/k
        assert int(unit.denom())%2 and (int(unit.numer())-3*int(unit.denom()))%8 == 0
        rounded = (2*a+d)//(2*d)
        scale = -int(c)*factorial(k)
        if previous is not None:
            old_scale, old_rounded, old_b = previous
            ratio = k*2**(2*2**k-1)
            assert scale == ratio*old_scale
            link = b-(ratio//k)*old_b
            assert v2(link.numer())-v2(link.denom()) == v2(k)-k-2
            defect = rounded-ratio*old_rounded
            valuation = (abs(rounded) & -abs(rounded)).bit_length()-1
            print(k, valuation, rounded % ratio == 0, defect.bit_length())
        previous = scale, rounded, b


def marked_minimum(k):
    """Return squared shortest length and (p,q) in the marked lattice."""
    n = 2**k
    c, b = next(forms(k, 0))
    u = fmpq(k+2, 16*n*n*4**(2*n-1))
    scale = lcm(int(u.denom()), int(b.denom()))
    basis = fmpz_mat([[0, int(scale*c)], [int(scale*u), -int(scale*b)]])
    reduced, change = basis.lll(transform=True)
    assert change*basis == reduced and abs(change.det()) == 1
    x, y = reduced.tolist()
    xx = sum(t*t for t in x)
    yy = sum(t*t for t in y)
    xy = sum(s*t for s, t in zip(x, y))
    assert 2*abs(xy) <= min(xx, yy)
    p, q = map(int, change.tolist()[int(yy < xx)])
    if q < 0:
        p, q = -p, -q
    norm = fmpq(min(xx, yy), scale**2)/u**2
    assert norm == q*q+((c*p-b*q)/u)**2
    return norm, p, q


def check_even_bands():
    count = 0
    for k in range(2, 7):
        t = 8*2**k-3
        _, b = next(forms(k, 0))
        den = int(b.denom())
        for p in primerange(isqrt(t)+1, t+1):
            a, u = divmod(t, p)
            if a%2 == 0 and u < p-a:
                assert den % p**(a+1) == 0 and den % p**(a+2) != 0, (k, p)
                count += 1
    print("verified even bands:", count)


def certify(k, d, height):
    n = 2**k
    h = 2*n-1
    t = 4*h+1
    size = d+1
    weight = size*height
    scale = 1
    for p in primerange(isqrt(t+2*d)+1,t+1):
        a,u = divmod(t,p)
        if p > weight and u+2*d < p-a and (2*h+1)%p <= u:
            scale *= p**(a+1)
    rounded = []
    with ctx.workprec(scale.bit_length()+8*n+128):
        for c,b in forms(k,d):
            value = scale*(arb.const_euler()*c-b)
            rounded.append(int(value.floor().unique_fmpz()))
    basis = fmpz_mat([[int(i==j) for j in range(size)]+[rounded[i]] for i in range(size)])
    reduced, transform = basis.lll(transform=True)
    assert transform*basis == reduced and abs(transform.det()) == 1
    bound = size*height**2+(1+weight)**2
    previous = 1
    for i in range(1,size+1):
        rows = fmpz_mat(reduced.tolist()[:i])
        det = (rows*rows.transpose()).det()
        assert det > previous*bound, (n,d,height,scale.bit_length(),i)
        previous = det
    print("certified N degree height scale-bits", n,d,height,scale.bit_length())


def positive_basis(k,d):
    n = 2**k
    data = list(forms(k,d))
    den = lcm(*(int(b.denom()) for _,b in data))
    constraint = fmpz_mat([[int(b*den)] for _,b in data]+[[-den]])
    normal,transform = constraint.hnf(transform=True)
    assert normal[0,0] == 1 and abs(transform.det()) == 1
    kernel = fmpz_mat(transform.tolist()[1:])
    assert not any((kernel*constraint).entries())
    basis = fmpz_mat([row[:-1] for row in kernel.tolist()])
    scale = 2**(12*n+4*d)
    with ctx.workprec(24*n+4*d+128):
        sizes = [int((scale*(arb.const_euler()*c-b)).floor().unique_fmpz()) for c,b in data]
    assert min(sizes)>0 and abs(basis.det()) == den
    basis = fmpz_mat([[x*y for x,y in zip(row,sizes)] for row in basis.tolist()])
    reduced,change = basis.lll(transform=True)
    assert change*basis == reduced and abs(change.det()) == 1
    return reduced,scale,sizes,data


def positive_certificate(k,d):
    n = 2**k
    reduced,scale,_,_ = positive_basis(k,d)
    prev = 1
    lower = []
    for i in range(1,d+2):
        rows = fmpz_mat(reduced.tolist()[:i])
        det = (rows*rows.transpose()).det()
        lower.append(fmpq(det,prev))
        prev = det
    with ctx.workprec(24*n+4*d+128):
        margin = arb(min(lower)).sqrt()/scale
        print("N, degree, log2 bound",n,d,float(margin.log()/arb(2).log()))
        return min(lower) > scale**2


def rounded_positive(k,d):
    reduced,scale,sizes,data = positive_basis(k,d)
    target = [sum(abs(int(x)) for x in col) for col in zip(*reduced.tolist())]
    coeff = fmpz_mat([target])*reduced.inv()
    rounded = [int((v+fmpq(1,2)).floor()) for v in coeff.entries()]
    vector = (fmpz_mat([rounded])*reduced).entries()
    w = [int(x)//y for x,y in zip(vector,sizes)]
    assert all(0 < x*y == z and 2*z <= 3*t for x,y,z,t in zip(w,sizes,vector,target))
    assert 3*sum(target)<scale
    verify_weights(k,w,data)
    return w


def verify_weights(k,w,data=None):
    assert min(w)>=0 and sum(w)>0
    if data is None:
        data = list(forms(k,len(w)-1))
    a = sum(x*c for x,(c,_) in zip(w,data))
    b = sum(x*v for x,(_,v) in zip(w,data))
    assert a.denom()==b.denom()==1
    with ctx.workprec(512):
        error = a*arb.const_euler()-b
        assert 0 < error < 1
        print("positive witness",2**k,len(w)-1,a,b,float(error))


def dual_bound(k,d):
    n = 2**k
    h = 2*n-1
    m = d+1
    values = [b for _,b in forms(k,d)]
    den = lcm(*(int(b.denom()) for b in values))
    nums = [int(b*den) for b in values]
    generators = fmpz_mat([[den*int(i==j) for i in range(m)] for j in range(m)]+[nums])
    basis = fmpz_mat(generators.hnf().tolist()[:m])
    assert abs(basis.det()) == den**(m-1)
    reduced,change = basis.lll(transform=True)
    assert change*basis == reduced and abs(change.det()) == 1
    prev = 1
    lower = []
    for i in range(1,m+1):
        rows = fmpz_mat(reduced.tolist()[:i])
        det = (rows*rows.transpose()).det()
        lower.append(fmpq(det,prev))
        prev = det
    upper = fmpq(k+2,16*n*n*4**h)
    ratio2 = min(lower)/(den*upper)**2
    print("dual N, degree, squared lower bound log2",n,d,float(arb(ratio2).log()/arb(2).log()))
    return ratio2


def image(k,d):
    values = [b for _,b in forms(k,d)]
    den = lcm(*(int(b.denom()) for b in values))
    nums = [int(b*den) for b in values]
    g = gcd(*(a-nums[0] for a in nums))
    assert g > 0
    common = gcd(g,den)
    step = g//common
    offset = (nums[0]*pow(den//common,-1,step))%step
    raw = fmpz_mat([[1,a] for a in nums]).hnf()
    assert raw[1,1] == g
    constraint = fmpz_mat([[a] for a in nums]+[[-den]])
    normal,transform = constraint.hnf(transform=True)
    assert normal[0,0] == 1 and abs(transform.det()) == 1
    kernel = fmpz_mat(transform.tolist()[1:])
    assert not any((kernel*constraint).entries())
    pairs = kernel*fmpz_mat([[1,0]]*len(nums)+[[0,1]])
    basis,change = pairs.hnf(transform=True)
    assert basis.tolist()[:2] == [[common,offset],[0,step]]
    weights = (change*kernel).tolist()[:2]
    for row in weights:
        assert sum(a*b for a,b in zip(row,values)) == row[-1]
    print("N, d, minimum W bits, step bits",2**k,d,common.bit_length(),step.bit_length())
    return common,offset,step,weights


if __name__ == "__main__":
    assert dual_bound(3,15) > 2**11
    assert dual_bound(4,25) > 2**42
    rounded_positive(3,15)
    rounded_positive(4,25)
    verify_weights(3,[3460925339732,3581530205126,3733501064921,4535846153806,
                      2924743882027,90196654707619,14061989464709,29563737308194,
                      270350289697103])
    verify_weights(4,[16829114541801352599031,31313352745374547624802,
                      279148595880676613655878,265278157975312834042948,
                      1017230271768921288048128,746041002018630324809143,
                      41565495536718393852216,11364271278604668174278233,
                      599732802832772739338312,34138239127480058407827986,
                      7713278303251445482213440])
    assert positive_certificate(2,4)
    assert positive_certificate(5,12)
    for k in (2,3,4):
        image(k,4)
    certify(5,4,2)
    certify(6,12,2)
