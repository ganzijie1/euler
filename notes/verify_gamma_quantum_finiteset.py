from fractions import Fraction as Q
from math import factorial


def check(E, N):
    k = len(E)
    W = Q(k+1, 2)-sum(Q(2,p) for p in E)
    factors = [(2, Q(1), Q(k-1,2))]
    for p in E:
        factors.extend([(p,Q(1,p),Q(-1,p)),(2,Q(p),Q(-3,p)),(3,Q(p),Q(2,p))])
    H = [Q(0)]
    for i in range(1,N+1):
        H.append(H[-1]+Q(1,i))
    A, B = H.copy(), [1]*(N+1)
    f = [factorial(i) for i in range(N+1)]
    for m,a,b in factors:
        for n in range(N,m-1,-1):
            for j in range(1,n//m+1):
                i = n-m*j
                w = (a**j*f[n]/(f[i]*f[j]))**2
                assert w.denominator == 1
                A[n] += w.numerator*(A[i]+b*H[j]*B[i])
                B[n] += w.numerator*B[i]
    for p in E:
        assert all(v.denominator%p for v in A)
        t = p
        while t <= N:
            assert B[t]%p == 2
            assert (A[t]/(W*B[t])).numerator%p == 0
            t *= p
    tested = 0
    for ell in range(max(E)+1,N+1):
        if any(ell%d == 0 for d in range(2,ell)):
            continue
        for n in range(ell,min(2*ell,N+1)):
            d = n-ell
            assert (B[n]-B[d])%ell == 0
            delta = ell*A[n]-B[d]
            assert delta.denominator%ell and delta.numerator%ell == 0
            if B[d]%ell and W.numerator%ell:
                assert (A[n]/(W*B[n])).denominator%ell == 0
            tested += 1
    print(k,N,W,float(A[N]/(W*B[N])),tested)


if __name__ == "__main__":
    check([5,7],125)
    check([5,7,11,13],100)
    for n in [12,24,48,96]:
        check([p for p in range(5,n+1) if all(p%d for d in range(2,p))],n)
