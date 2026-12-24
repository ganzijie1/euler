"""Certify the rate defect for all p-adic c by Newton interpolation."""
from fractions import Fraction as Q
from math import factorial


def pairing(p, c, r, perturb=False, scale=1):
    u = [Q(1)]
    total = Q(0)
    for n in range(1, p*p+1):
        v = -u[n-1]
        for j in (p, p*p):
            if n >= j:
                v += (p*c-1)*scale**j*u[n-j]/r**(j-1)
        if perturb:
            for j in range(2*p-1,n+1,p-1):
                v += j*u[n-j]/r**(j-1)
        u.append(v/n)
        assert u[n].denominator % p
        total += (-1)**(n-1)*factorial(n-1)*u[n]
    return total.numerator*pow(total.denominator, -1, p**p) % (p**p)


def certify(p):
    r = p+1
    data = [(pairing(p,c,r*r)-2*pairing(p,c,r)+pairing(p,c,1)) % (p**p)
            for c in range(p+1)]
    assert data == [p**p-p**(p-1)]*(p+1)
    return p, data[0]


def mixed(p):
    modulus = p**p
    for r,s in ((2,p+1),(p*p+1,2),(p+1,2*p+1)):
        expected = -p**(p-1)*((r**(p-1)-1)//p)*((s**(p-1)-1)//p)
        for c in (-1,0,1,p+2):
            defect = (pairing(p,c,r*s)-pairing(p,c,r)
                      -pairing(p,c,s)+pairing(p,c,1))
            assert (defect-expected)%modulus == 0


def equivariant(p):
    for r in (1,2,p+1,2*p+1):
        for c in (0,1):
            shift = pairing(p,c,r,True)-pairing(p,c,r)
            assert (shift-p**(p-1)) % (p**p) == 0


def unrestricted_average(p):
    # V = U_0 exp(sum_{j=p+1}^{p^2} X^j); compute V(X)^r before rescaling.
    modulus = p**p
    def value(r):
        u = [Q(1)]
        total = 0
        for n in range(1,p*p+1):
            v = -u[n-1]+sum(j*u[n-j] for j in range(p+1,n+1))
            for j in (p,p*p):
                if j<=n:
                    v -= u[n-j]
            u.append(r*v/n)
            term = u[n]*((-1)**(n-1)*factorial(n-1))
            total += term.numerator*pow(term.denominator*r**n,-1,modulus)
        return total%modulus

    defects = []
    for i in range(1,p):
        z = pow(i,p**(p+1),p**(p+2))
        defects.append((value(z*(1+p)**2)-2*value(z*(1+p))+value(z))%modulus)
    assert (sum(defects)+(p-1)*p**(p-1))%modulus==0
    return len(set(defects))


def moving_parameter(p):
    for r in (1+p,2,1+p*p):
        x = Q(1,r**(p-1))
        target = -sum((1-x)**j/(p*j) for j in range(1,p+1))
        target_mod = target.numerator*pow(target.denominator,-1,p**p)
        for c in (0,1):
            goal = pairing(p,c,1)+target_mod
            d = c
            for k in range(1,p+1):
                d = (d+pairing(p,d,r)-goal) % (p**k)
            assert (pairing(p,d,r)-goal) % (p**p)==0
            assert (d-c-p**(p-2)*((r**(p-1)-1)//p)) % (p**(p-1))==0


def tangent(p):
    slopes = {}
    cutoff = p*(p+5)
    powers = []
    j = p
    while j <= cutoff:
        powers.append(j)
        j *= p
    def evaluate(c,d):
        u = [Q(1)]
        slope = Q(0)
        baseline = Q(0)
        for n in range(1,cutoff+1):
            v = -u[n-1]
            deriv = Q(0)
            for j in powers:
                if n>=j:
                    coeff = p*c-1+(p*p*d if j>=p*p else 0)
                    v += coeff*u[n-j]
                    deriv += Q(coeff*(1-j),j)*u[n-j]
            u.append(v/n)
            slope += (-1)**(n-1)*factorial(n-1)*deriv
            baseline += (-1)**(n-1)*factorial(n-1)*u[n]
        normalized = slope*Q(p,1-p)
        return normalized,baseline

    for c in (0,1,-1,1+p,1+p*p,1+p**3):
        normalized,_ = evaluate(c,0)
        slopes[c] = normalized
        assert normalized.denominator%p
        assert (normalized.numerator-(1-p**(p-2))*normalized.denominator) % p**(p-1)==0
    for v in range(4):
        base = 0 if v==0 else 1
        delta = slopes[base+p**v]-slopes[base]
        assert (delta.numerator-p**(p-1+v)*delta.denominator)%p**(p+v)==0

    target,z0 = evaluate(0,0)
    for d in (1,p,p*p):
        c = 0
        for k in range(1,5):
            delta = (target-evaluate(c,d)[0])/p**(p-1)
            c = (c+delta.numerator*pow(delta.denominator,-1,p**k))%p**k
        slope,z = evaluate(c,d)
        assert (slope-target).numerator%p**(p+3)==0
        assert (c+p*d)%(p*p*d)==0
        assert (z-z0-p*d).numerator%(p*p*d)==0


def scaling(p):
    for a in (1+p,1+p*p):
        shift = sum(Q((-1)**(j-1)*(a-1)**j,j) for j in range(1,p+1))
        for c in (0,1):
            for r in (1,2,1+p):
                delta = pairing(p,c,r,scale=a)-pairing(p,c,r)-shift
                assert delta.numerator%p**p==0


def freeze(p, level):
    first = p**(level+1)
    for t in (1,2):
        a = 1+p**t
        shifts = {}
        for r in (1,2,p+1):
            def truncated(cap):
                u = [Q(1)]
                z = Q(0)
                for n in range(1,first+3):
                    v = -u[n-1]
                    j = p
                    while j<=n:
                        v -= a**min(j,cap)*u[n-j]/r**(j-1)
                        j *= p
                    u.append(v/n)
                    assert u[n].denominator%p
                    z += (-1)**(n-1)*factorial(n-1)*u[n]
                return z
            delta = truncated(first//p)-truncated(first)
            shifts[r] = delta
            order = sum((first-1)//p**i for i in range(1,level+1))+t-1
            assert delta.numerator%p**order==0
            assert delta.numerator%p**(order+1)!=0
        relative = shifts[p+1]-shifts[1]
        assert relative.numerator%p**(order+1)==0
        assert relative.numerator%p**(order+2)!=0

        # Compare two nontrivial frozen scales after aligning their lower jets.
        d = 1+p**(t+1)
        ratio = Q(a,d)
        lead = Q(a**(first//p),first)*(ratio**(first-first//p)-1)
        diff = factorial(first-1)*lead*(Q(1,(p+1)**(first-1))-1)
        assert diff.numerator%p**(order+1)==0
        assert diff.numerator%p**(order+2)!=0


def cross_level(p):
    w = p*p+p-1
    precision = w+5
    modulus = p**precision
    def value(level,a,r):
        u = [Q(1)]
        z = Q(0)
        for n in range(1,p*precision+1):
            v = -u[n-1]
            j = p
            while j<=n:
                v -= a**min(j,p**level)*u[n-j]/r**(j-1)
                j *= p
            u.append(v/n)
            z += (-1)**(n-1)*factorial(n-1)*u[n]
        return z.numerator*pow(z.denominator,-1,modulus)%modulus

    center = value(1,1,1)
    base_rate = value(1,1,1+p)-center
    base_square = value(1,1,(1+p)**2)-center
    for level,t in ((1,p*p),(2,1)):
        a = 1
        for digit in range(3):
            for i in range(p):
                trial = a+i*p**(t+digit)
                z = value(level,trial,1)
                diff = value(level,trial,1+p)-z-base_rate
                if (diff-p**w)%p**(w+digit+1)==0:
                    a = trial
                    break
            else:
                raise AssertionError("lift failed")
        assert (z-center)%p**t==0 and (z-center)%p**(t+1)!=0
        square = value(level,a,(1+p)**2)-z-base_square
        curvature = square-(2+p)*diff
        assert (curvature+p**(level+1)*diff)%p**(w+level+2)==0
        assert curvature%p**(w+level+2)!=0


def unknown_reference():
    p = 3
    precision = 50
    modulus = p**precision
    def value(level,a,c,r):
        u = [Q(1)]
        z = Q(0)
        for n in range(1,p*precision+1):
            v = -u[n-1]
            j = p
            while j<=n:
                v += (p*c-1)*a**min(j,p**level)*u[n-j]/r**(j-1)
                j *= p
            u.append(v/n)
            z += (-1)**(n-1)*factorial(n-1)*u[n]
        return z.numerator*pow(z.denominator,-1,modulus)%modulus
    center = [value(2,1,0,r) for r in (1,4,16,64)]
    fourth = []
    for level,t in ((2,27),(3,1)):
        a = 1+(level-1)*p**t
        c = 0
        for digit in range(3):
            for i in range(p):
                trial = c+i*p**(35+digit)
                z = value(level,a,trial,1)-center[0]
                diff = value(level,a,trial,4)-center[1]-z
                if diff%p**(38+digit)==0:
                    c = trial
                    break
            else:
                raise AssertionError("parameter lift failed")
        assert z%p**t==0 and z%p**(t+1)!=0
        k = (value(level,a,c,16)-center[2]-z)%modulus
        assert (k-p**39)%p**40==0
        for digit in range(1,precision-39):
            for i in range(p):
                aa = a+i*p**(t+digit)
                for j in range(p):
                    cc = c+j*p**(35+digit)
                    z = value(level,aa,cc,1)-center[0]
                    diff = value(level,aa,cc,4)-center[1]-z
                    if diff%p**(38+digit)==0:
                        break
                else:
                    raise AssertionError("D lift failed")
                k = value(level,aa,cc,16)-center[2]-z-5*diff
                if (k-p**39)%p**(40+digit)==0:
                    a,c = aa,cc
                    break
            else:
                raise AssertionError("K lift failed")
        for digit in (precision-2,precision-1):
            c %= p**(digit-2)
            for j in range(p):
                cc = c+j*p**(digit-2)
                z = value(level,a,cc,1)-center[0]
                diff = value(level,a,cc,4)-center[1]-z
                if diff%p**(digit+1)==0:
                    c = cc
                    break
        assert diff%modulus==0
        assert (value(level,a,c,16)-center[2]-z)%modulus==p**39
        fourth.append((value(level,a,c,64)-center[3]-z)%modulus)
    assert (fourth[0]-fourth[1])%p**43==2*p**42
    print("Fourth-rate separation:",fourth)


def profiles():
    def frame(c,r,n):
        u = [Q(1)]
        for i in range(1,n+1):
            v = -u[i-1]
            j = 3
            while j<=i:
                v += (3*c-1)*u[i-j]/r**(j-1)
                j *= 3
            u.append(v/i)
        return u
    def z(c,r):
        return sum((-1)**(i-1)*factorial(i-1)*v for i,v in
                   enumerate(frame(c,r,70)) if i)
    def profile(m,r):
        t = Q(r,r**m)
        val = Q(0)
        for j,v in enumerate(frame(0,r,21)):
            val += t*v
            t *= -(m+j)
        return val
    def ratios(f):
        a,b,c,d = [f(r) for r in (1,4,16,64)]
        return (c-5*b+4*a)/(b-a),(d-a)/(b-a)
    k,t = ratios(lambda r:z(3**12,r)-z(0,r))
    for m in (27,81,243,729,0):
        h,u = ratios(lambda r:profile(m,r))
        v = (t-u)/(k-h)
        residue = v.numerator*pow(v.denominator,-1,243)%243
        if m!=27:
            assert residue==(198 if m==81 else 36)
        assert residue%81==(9 if m==27 else 36)
        print(m,residue)


if __name__ == "__main__":
    profiles()
    unknown_reference()
    for p in (3,5,7,11,13):
        mixed(p)
        equivariant(p)
        moving_parameter(p)
        tangent(p)
        scaling(p)
        freeze(p,1)
        if p<=5:
            freeze(p,2)
            cross_level(p)
        print(certify(p),unrestricted_average(p))
