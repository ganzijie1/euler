"""Check local expansion and companion matrices independently of the asymptotic argument."""
import sympy as sp
import numpy as np


def series():
    b,u,t,r = sp.symbols('b u t r')
    v = -r*t/(b*u)+(b-2)*r**2*t**2/(2*b**2*u**2)
    check = sp.series(sp.exp(b*v)*(1+r*t/u*sp.exp(-v)),t,0,3)
    assert sp.simplify(check.removeO()-1)==0


def run(b):
    x,y = 2**b,2**(b-1)
    n = x+(b-1)*y/b
    K = 2*((b*x+(b-1)*y)//(2*b*b))
    A,B = x/n,(1-1/b)*y/n
    k = K/n
    d = 2*b-1
    s = 1+(b-1)*k/(2*b)+0.4/b**4
    coeff = np.zeros(d+1)
    for i in range(b):
        coeff[i] += s-k*i/b
        coeff[i+b] -= A
        coeff[i+b-1] -= B
    roots = np.roots(coeff)
    z = 1/roots
    M = np.zeros((d,d))
    M[:-1,1:] = np.eye(d-1)
    M[-1,:] = -coeff[:0:-1]/coeff[0]
    W = roots[None,:]**np.arange(d)[:,None]
    residual = np.max(np.abs(M@W-W*roots))
    poly = sum(z**j for j in range(b))
    deriv = sum(j*z**j for j in range(b))
    F = A*z**b+B*z**(b-1)+(k/b)*deriv/poly
    assert residual<2.e-9 and np.max(np.abs(F-s))<2.e-9
    reps = sorted(np.log(abs(z[np.imag(z)>=0])))
    print(b, 'residual', format(residual,'.3g'), 'min gap',format(min(np.diff(reps)),'.3g'),
          'condition',format(np.linalg.cond(W),'.4g'))


if __name__=='__main__':
    series()
    for b in [6,8,10,15,20,25,32,40]:
        run(b)
