from math import pi,log,prod
from mpmath import mp
from verify_gamma_bernoulli_oddtriangle import row,rational,arb,ctx


def constant(limit, terms):
    c = pi/9
    K = float(mp.nsum(lambda s: (-1)**s*2*mp.zeta(2*s+2)*mp.pi**(4*s)/
                      ((2*mp.pi)**(2*s+2)*mp.factorial(2*s+1)),[0,mp.inf]))
    w = [float(mp.zeta(2*j+2))/(4**j*2*pi*pi) for j in range(terms)]
    g = [1.0]*terms
    # G_0(-x) = 1/(1-x)
    r = 1.
    total = 0.
    for i in range(limit+1):
        if i:
            for a in (2*i-1,2*i,2*i-1):
                for j in range(terms-1,0,-1):
                    g[j] -= g[j-1]/a**2
            for a in (6*i-3,6*i-1,6*i+1):
                for j in range(1,terms):
                    g[j] += g[j-1]/a**2
            r *= 729*((2*i-1)**2*(2*i)/((6*i-3)*(6*i-1)*(6*i+1)))**2
        total += r*sum(a*b for a,b in zip(g,w))/(K*c)-(1/i if i else 0)
    return K,float(mp.euler)+total+1/(728*pi*pi*K*c)


if __name__ == '__main__':
    for lim in (100,1000,10000):
        K,B = constant(lim,32)
        print(lim,K,B,flush=True)
    for n in (8,16,32,64,128,256):
        ctx.prec = 16*n+256
        err = 16**n*arb.const_euler()-arb(rational(row(n)))
        val = float(err*729**n/16**n)*n/(2*728*K*(pi/9)**2)
        print(n, val-log(n),val/(log(n)+B),flush=True)
