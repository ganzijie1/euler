from fractions import Fraction as Q
from math import factorial, isqrt
from mpmath import mp


def residue(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def verify(limit):
    H = [Q(0)]
    f = [factorial(i) for i in range(limit+1)]
    for i in range(1,limit+1):
        H.append(H[-1]+Q(1,i))
    B = []
    checked = 0
    primes = [p for p in range(11,limit+1) if all(p%k for k in range(2,isqrt(p)+1))]
    for n in range(limit+1):
        a = b = Q(0)
        for k in range(n//7+1):
            for j in range((n-7*k)//5+1):
                i = n-7*k-5*j
                w = (Q(f[n],f[i]*f[j]*f[k])*Q(14,5)**(j-k))**2
                a += w*(12*H[i]-H[j]-H[k])
                b += w
        B.append(b)
        R = a/(10*b)
        for p in primes:
            if p <= n < 2*p:
                u = residue(B[n-p],p)
                assert residue(b,p) == u and residue(p*a,p) == 12*u%p
                if u:
                    assert R.denominator%p == 0 and R.denominator%(p*p)
                checked += 1
        for p in (5,7):
            m = n
            while m>1 and m%p == 0:
                m //= p
            if n>1 and m==1:
                assert residue(b,p)==2 and residue(n*a,p)==12%p
        if n in (5,7,25,49,125,150):
            print(n, mp.nstr(mp.mpf(R.numerator)/R.denominator-mp.euler,8),R.denominator.bit_length())
    print("verified",checked)


def window(w, width):
    # Weights relative to the mode, and both geometric tails.
    m = int(w)
    lo = max(0, m-width)
    hi = m+width
    weights = {m: (mp.mpf(1), mp.harmonic(m))}
    for i in range(m,hi):
        a,b = weights[i]
        weights[i+1] = a*(w/(i+1))**2, b+mp.mpf(1)/(i+1)
    for i in range(m,lo,-1):
        a,b = weights[i]
        weights[i-1] = a*(i/w)**2, b-mp.mpf(1)/i
    left, right = (lo/w)**2, (w/(hi+1))**2
    tail = weights[lo][0]*left/(1-left)+weights[hi][0]*right/(1-right)
    return weights,tail


def saddle(x0):
    c = mp.mpf(14)/5
    n = int(mp.nint(x0+5*c*x0**5+7*x0**7/c))
    x = mp.findroot(lambda t:t+5*c*t**5+7*t**7/c-n,x0)
    y,z = c*x**5,x**7/c
    I,ti = window(x,80)
    J,tj = window(y,int(13*mp.sqrt(y))+100)
    K,_ = window(z,(len(I)+5*len(J))//7+5)
    a = b = mp.mpf(0)
    for i,(wi,hi) in I.items():
        for j in range(min(J)+(3*(n-i)-min(J))%7,max(J)+1,7):
            k = (n-i-5*j)//7
            if k < 0:
                continue
            wj,hj = J[j]
            wk,hk = K[k]
            weight = wi*wj*wk
            a += weight*(12*hi-hj-hk)
            b += weight
    lead = 6*mp.pi/5*mp.exp(-4*x)
    tail = 3*(1+mp.log(n))*(ti*(len(J)+tj)+tj*len(I))/b
    assert tail < lead*mp.mpf('1e-12')
    print(n,mp.nstr((a/(10*b)-mp.euler)/lead,10),mp.nstr(tail/lead,3))


if __name__ == "__main__":
    mp.dps = 60
    verify(150)
    for x0 in (3,5,7,10):
        saddle(x0)
