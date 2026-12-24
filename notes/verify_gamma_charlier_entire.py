from verify_gamma_charlier import approximant
import mpmath as mp

mp.mp.dps = 100

def V(z):
    term = mp.mpf(1)
    total = term
    for k in range(1,260):
        term *= -z*(z-k+1)/k**2
        total += term*z/(z-k)
    return total*mp.rgamma(1-z)

for n in range(21):
    a = approximant(n) if n else 0
    v = n**n
    dv = v*(int(n>0)+mp.mpf(a.numerator)/a.denominator-mp.euler)
    h = mp.mpf('1e-30')
    upper,lower = V(n+h),V(n-h)
    assert abs((upper+lower)/2-v)<v*mp.mpf('1e-45')
    assert abs((upper-lower)/(2*h)-dv)<v*mp.mpf('1e-34')
print('Checked V and derivative at 0 through 20')
