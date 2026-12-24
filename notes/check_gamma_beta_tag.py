"""Finite checks for the Beta factors and the sparse Fourier argument."""
from math import comb
import mpmath as mp


def tag_test():
    mp.mp.dps = 110
    for m in (1, 2, 3):
        d = 4*m+2
        z = mp.mpf(5)/2**14
        real = 2*sum((-1)**j*comb(d,j)*(mp.loggamma(1+2*(2*j+1)*z)
                     -2*mp.loggamma(1+(2*j+1)*z)) for j in range(d+1))
        def integrand(t):
            return 2*mp.exp(-z*t)*(-mp.expm1(-2*z*t))**d/(t*(mp.exp(t/2)+1))
        integral = mp.quad(integrand, [0, 1, 10, 50, 200, mp.inf])
        assert real > 0 and abs(real/integral-1) < mp.mpf("1e-55")
        print("m",m,"log G",mp.nstr(real,10),"relative error",mp.nstr(abs(real/integral-1),5))


def fourier_test():
    for q in range(5,11):
        Q = 1<<q
        g = Q//8
        def f(x):
            return 1 if x%Q < Q//2 else -1
        def psi2(x):
            return 2*(x%Q)-Q
        def add(row,a,c):
            row[a%(Q//2)] += c*f(a)
        for eps in (-1,1):
            for b in (1,3,7,13,25):
                left = [0]*(Q//2)
                right = left.copy()
                for v in range(1,Q,2):
                    val = 4*psi2(v*b)-2*psi2(v*b*2)
                    add(left,pow(v,eps,Q),val)
                for i in range(g):
                    a = pow(5,i,Q)
                    power = pow(a*pow(b,-1,Q),eps,Q)
                    add(right,power,-4*Q*f(a))
                    add(right,-power,4*Q*f(a))
                assert left == right
        F = [f(pow(5,i,Q)) for i in range(g)]
        B = [F[0]+F[-1]]+[F[i]-F[i-1] for i in range(1,g)]
        assert all(b%2==0 for b in B) and sum(B)%4==2
    print("Fourier identities passed")


def sparse_test():
    Q=2**25
    for eps in (-1,1):
        indices = [pow(sign*h*u*j,eps,Q) for h in (31,37,41,43)
                   for u in (19,23,29) for j in range(1,18,2) for sign in (-1,1)]
        assert len(set(indices))==len(indices)
        bound=max(sum(4*((a-b)&(b-a)) for b in indices if a!=b) for a in indices)
        assert bound < Q
        print("indices",len(indices),"max inverse loss",bound/Q)


if __name__=="__main__":
    fourier_test()
    sparse_test()
    tag_test()

