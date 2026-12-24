from verify_gamma_quantum_pick_threshold import Q, S, coeffs, fmpq_mat
from mpmath import mp


def check(q, Z, n):
    a = q-1
    w = S([0,1])
    C = Z(w*(-q*q*w/(1+a*w)).exp())
    m = [C[j+1] for j in range(2*n+2)]
    assert m[:2]==[1,2-q*q]

    def low(v,b):
        H = fmpq_mat([[v[i+j+1]+b*v[i+j] for j in range(n)] for i in range(n)])
        d = fmpq_mat([[v[i]] for i in range(n)])
        return (d.transpose()*H.solve(d))[0,0]

    left,right = low(m,a),(1-low(m[1:],a))/a
    lower2 = low(m,0)
    assert left<right and lower2>right
    mp.dps = 60
    def real(x):
        return mp.mpf(int(x.p))/int(x.q)
    r1,r2 = [mp.besseljzero(0,i)**2/4 for i in (1,2)]
    assert real(left)<r1<real(right)<real(lower2)<r2
    print(q,n,mp.nstr(real(left),18),mp.nstr(real(right),18),mp.nstr(real(right-left),6),
          mp.nstr(real(lower2),12),flush=True)


if __name__=="__main__":
    Z = coeffs(100)
    for q in [Q(11,10),Q(23,20)]:
        for n in [8,16,32]:
            check(q,Z,n)
