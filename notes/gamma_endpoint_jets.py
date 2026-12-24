"""Check the two-endpoint jet determinant at primes above n/2."""
from math import comb, factorial as fac
from flint import fmpq as Q, fmpq_mat
from sympy import primerange


def check_transform(N,r):
    H = [Q(0)]
    for i in range(1,N+2*r):
        H.append(H[-1]+Q(1,i))
    C = [comb(N+i,i) for i in range(r)]
    def entry(i,j):
        if i==j:
            return H[N+i]-2*H[i]
        if i>j:
            return Q(-1,i-j)
        return (2-Q(C[i],C[j]))/(j-i)
    def mat(f):
        return fmpq_mat([[f(i,j) for j in range(r)] for i in range(r)])
    L = mat(lambda i,j:comb(i,j))
    U = mat(lambda i,j:comb(N+j,j-i) if j>=i else 0)
    A = mat(lambda i,j:comb(N+i+j,j)*(H[N+i+j]-2*H[j]))
    S = mat(lambda i,j:(-1)**i*C[i] if i==j else 0)
    assert S*L.inv()*A==mat(entry)*S*U
    t = r-1
    V = mat(lambda i,j: Q(comb(j,i),comb(t,i)))
    skew = mat(lambda i,j: H[N+i]-H[i]-H[t-i] if i==j else Q(1,j-i))
    assert V*mat(entry)==skew*V


def check(limit):
    count = 0
    H = [Q(0)]
    for i in range(1,2*limit+1):
        H.append(H[-1]+Q(1,i))
    for c in (Q(0),Q(3,7),Q(-5,2)):
        rows = []
        for n in range(1,limit+1):
            row = []
            for k in range(limit//2+1):
                P = sum(Q(comb(n,i)*(-1)**(i-k-1)*fac(i-k-1),fac(i))
                        for i in range(k+1,n+1))
                Z = sum(Q(comb(n,i),fac(i)*fac(k-i))*(H[k-i]-c)
                        for i in range(min(n,k)+1))
                assert P-Z == Q(comb(n+k,k),fac(k))*(H[n+k]-2*H[k]+c)
                row.append(P-Z)
            rows.append(row)
            for p in primerange(2,n+1):
                if int(c.q)%p==0 or p*p<=n:
                    continue
                for r in range(1,min(n%p+1,limit//2+1)+1):
                    det = fmpq_mat([v[:r] for v in rows[-r:]]).det()
                    u = det*p**r
                    for j in range(r):
                        u *= fac(j)
                    diff = u-H[n//p]**r
                    assert int(diff.q)%p and int(diff.p)%p==0
                    count += 1
    return count


if __name__ == '__main__':
    for N in range(21):
        for r in range(1,13):
            check_transform(N,r)
    print(check(32))
