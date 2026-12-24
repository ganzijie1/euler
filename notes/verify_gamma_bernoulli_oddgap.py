from math import comb
import mpmath as mp

mp.mp.dps = 100
r = mp.mpf('0.01')
eta = 1-(1+r)**-2
u = 1/(1+mp.sqrt(4+2*r))
x = 1-u*u
h = 2*mp.log(2/(1+mp.sqrt(1-eta)))-r*mp.log(eta)
lam = mp.log(4)-h-mp.log(u*(1-u)**2*x**r)
sigma2 = eta*(1+r)**3/2
diag = u/(1-u)**2
det = diag*(diag+2*r*u*u/x**2)
limit = (1+r)*eta/(x-eta)/mp.sqrt(2*mp.pi*sigma2)*2*mp.pi*u/mp.sqrt(det)/4


def beta_mass(m):
    k = m//100
    # C(y/4)^(2m) with C the Catalan series
    f = [mp.mpf(m)*comb(2*m+2*j, j)/(m+j)/4**j for j in range(k)]
    g = [mp.mpf(comb(2*j, j))/4**j for j in range(k)]
    # z^-1 (1-z)^2 / z = z^-2 - 2z^-1 + 1
    g = [v+(1-2*v+int(j == 0))/(2*m+2) for j,v in enumerate(g)]
    a = mp.mpf(m+1)/2
    moments = [mp.beta(a+i, m+1)**2 for i in range(k)]
    total = 0
    for j in range(k):
        total += moments[0]*mp.fdot(f[:j+1], g[j::-1])
        moments = [v-w for v,w in zip(moments, moments[1:])]
    return total/4**(m+1)


for m in (100, 200, 400, 800, 1600, 3200, 6400):
    ratio = beta_mass(m)*mp.exp(m*lam)*m**1.5/limit
    print(m, mp.nstr(ratio, 12))
    assert abs(ratio-1) < mp.mpf(20)/m
