"""Check the transformed row against independent Chebyshev interpolation."""
import mpmath as mp

mp.mp.dps = 85
def kernel(z):
    if not z:
        return mp.mpf(1)/16
    return mp.tanh(mp.sqrt(z)/4)/(4*mp.sqrt(z))

for n in [2, 5, 10, 19]:
    for L in [mp.mpf(3), mp.mpf(8)]:
        y = lambda z: 2*z/L**2-1
        C = lambda z: mp.chebyt(n, y(z))
        d = lambda h: 4*mp.pi**2*(2*h+1)**2
        roots = [L**2*(1+mp.cospi(mp.mpf(2*j+1)/(2*n)))/2 for j in range(n)]
        weights = [kernel(r)/mp.fprod(r-u for u in roots if u != r) for r in roots]
        vals = []
        for i in range(n+1):
            z = L**2*(1+mp.cospi(mp.mpf(i)/n))/2
            interp = mp.fprod(z-r for r in roots)*sum(w/(z-r) for w,r in zip(weights,roots))
            W = (-1)**i*C(-d(0))*(kernel(z)-interp)
            assert W >= 2/(z+d(0))-mp.mpf('1e-50') and W <= kernel(z)+mp.mpf('1e-50')
            vals.append(W)
            if i == n//2:
                direct = mp.nsum(lambda h: 2*C(-d(0))/((z+d(h))*C(-d(h))), [0,mp.inf])
                assert abs(W-direct) < mp.mpf('1e-43')
        print(n, int(L), mp.nstr(min(vals),8), mp.nstr(max(vals),8))

