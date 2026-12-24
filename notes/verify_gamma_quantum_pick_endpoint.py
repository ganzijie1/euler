from math import gcd, lcm, factorial
from flint import fmpq_mat
from verify_gamma_quantum_pick_threshold import Q, S, coeffs
from verify_gamma_quantum_mirror_pick import order


def check(X, n, q):
    matrix = fmpq_mat([[X[n+i-j] for j in range(n)] for i in range(n)])
    v = matrix.solve(fmpq_mat([[-X[n+i+1]] for i in range(n)]))
    den = lcm(*(int(v[j,0].q) for j in range(n)))
    B = S([den]+[den*v[j,0] for j in range(n)])
    C = B*X
    den *= lcm(*(int(C[j].q) for j in range(n+1)))
    B = S([den]+[den*v[j,0] for j in range(n)])
    C = B*X
    assert all(C[j].q == 1 for j in range(n+1))
    assert all(C[j] == 0 for j in range(n+1,2*n+1))
    for p in [5,7,11,13,17,19,23,29,31,37,41,43,47]:
        if p*p <= 2*n or q.q % p == 0:
            continue
        mu = min(p*order(B[j],p)+3*j for j in range(n+1) if B[j])
        a = next(j%p for j in range(n+1) if B[j] and p*order(B[j],p)+3*j==mu)
        assert 2*((mu-3*a)//(3*p)) >= (2*n-a-1)//p
    P1, Q1 = (int(sum(poly[j] for j in range(n+1))) for poly in [C,B])
    assert Q1 != 0
    for p, d in q.q.factor():
        p, d = int(p), int(d)
        assert order(Q(Q1,den),p) == -2*d*n-order(Q(factorial(2*n-1),factorial(n-1)),p)
    print(n, den.bit_length(), Q1.bit_length(), gcd(P1,Q1), Q1 > 0)


if __name__ == "__main__":
    Z = coeffs(52)
    w = S([0,1])
    for q in [Q(15,13), Q(115443,100000)]:
        X = Z(w*(-q*q*w/(1+(q-1)*w)).exp())
        assert X.prec > 48
        print(q, "n bits_Q0 bits_Q1 gcd positive")
        for n in range(1,25):
            check(X,n,q)
