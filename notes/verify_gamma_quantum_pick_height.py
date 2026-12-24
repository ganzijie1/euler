from math import factorial
from verify_gamma_quantum_pick_threshold import Q, S, coeffs
from verify_gamma_quantum_mirror_pick import order
from flint import fmpq_mat


def minors(q, Z):
    w = S([0, 1])
    X = Z(w*(-q*q*w/(1+(q-1)*w)).exp())
    H = w*(X/w).log().derivative()
    for p, k in [(5, 1), (5, 2), (7, 3), (11, 2), (11, 5)]:
        r = k*p
        for seq in [X, H]:
            mat = fmpq_mat([[seq[r+1+i-j] for j in range(r)] for i in range(r)])
            assert order(mat.det(), p) == -3*k*r
    print("minors", 10)


def verify(q, Z, n):
    w = S([0, 1])
    X = Z(w*(-q*q*w/(1+(q-1)*w)).exp())
    H = w*(X/w).log().derivative()
    checks = 0
    for p in range(5, n):
        if q.q % p == 0 or any(p % j == 0 for j in range(2, int(p**0.5)+1)):
            continue
        for m in range(1, (n-1)//p+1):
            j = m*p+1
            for seq, b in [(X, 1), (H, 2)]:
                unit = seq[j]*factorial(m)*p**(3*m)
                assert order(unit, p) == 0
                assert (unit.p-b*2**m*unit.q) % p == 0
                checks += 1
    return checks


def perturbations(Z, n):
    w = S([0,1])
    q = Q(15,13)
    X = Z(w*(-q*q*w/(1+(q-1)*w)).exp())
    count = 0
    for j in [1, 2, 3, 5]:
        tail = S([Q(0) if i < j else Q((-1)**i,factorial(i)) for i in range(n+1)])
        error = w*(1+tail/(X/w)).log().derivative()
        assert error.prec > n
        for p in range(5,n):
            if p == 13 or p <= j or any(p%i == 0 for i in range(2,int(p**0.5)+1)):
                continue
            for m in range(1,(n-j)//p+1):
                delta = error[m*p+j]*p**(3*m)*factorial(m)-j*tail[j]*(-2)**m
                assert delta.q%p and delta.p%p == 0
                count += 1
    print("perturbations", count)


def mixed(Z, n):
    w = S([0, 1])
    def evaluate(t):
        def pair(q):
            a = q-1
            X = Z(t*w*(-q*q*w/(1+a*w)).exp()) if t else S([0])
            H = (1-w)*(1-a*a*w)/(1+a*w)**2
            if t:
                H = w*(X/w/t).log().derivative()+1
            return X, H
        X, H = pair(Q(15,13))
        Y, J = pair(Q(23,20))
        return X*J+w*H.derivative()*H+Y*H+J-H
    F = evaluate(1)
    values = [evaluate(t) for t in range(6)]
    checks = 0
    for d in range(1, 6):
        poly = S([0])
        for i in range(d+1):
            term = S([values[i][d]])
            for j in range(d+1):
                if i != j:
                    term *= (w-j)/(i-j)
            poly += term
        for p in [17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]:
            if p <= 11*d:
                continue
            for m in range(1, (n-d)//p+1):
                delta = (F[m*p+d]*factorial(m)*p**(3*m)
                         -2**m*sum(poly[j]*j**m for j in range(1,d+1)))
                assert delta.q % p and delta.p % p == 0
                checks += 1
    return checks


if __name__ == "__main__":
    n = 190
    Z = coeffs(n+2)
    for q in [Q(0), Q(23,20), Q(15,13), Q(577,500)]:
        print(q, verify(q, Z, n))
    print("mixed", mixed(Z, n))
    minors(Q(15,13), Z)
    perturbations(Z, n)
