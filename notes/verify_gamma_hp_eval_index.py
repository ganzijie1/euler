from flint import fmpz_mat as Z, fmpq as Q
from math import comb, factorial, lcm, gcd, prod

def check(n,c):
    H = [Q(0)]
    for j in range(1,n+1):
        H.append(H[-1]+Q(1,j))
    U = [comb(n,i)**2*factorial(i)*(2*H[n-i]-H[i]-c) for i in range(n+1)]
    V = [i*U[i]+comb(n,i)**2*factorial(i) for i in range(n+1)]
    Y = [[Q(1)],U,V]
    D = lcm(*range(1,2*n+2))**2*int(c.denominator)
    g = gcd(*(int(D*sum(y)) for y in Y))
    def make(s,shift):
        def entry(i,h,j):
            if not 0<=j-i<len(Y[h]): return 0
            x = Q(D*factorial(i+shift),factorial(j+shift))*Y[h][j-i]
            assert x.denominator==1
            return x.numerator
        return Z([[entry(i,h,j) for j in range(n+s+1)] for i in range(s+1) for h in range(3)])
    def index(A):
        return int(prod(abs(A[i,i]) for i in range(A.ncols())))
    results = []
    for s in range(n//2,n+1):
        mat = make(s,0)
        A,T = mat.hnf(transform=True)
        de = index(A)
        assert de
        rows = T.tolist()[n+s+1:]
        v = [[sum(factorial(i)*row[3*i+h] for i in range(s+1)) for h in range(3)] for row in rows]
        if s>n//2:
            I = gcd(*(int(x[h]*y[(h+1)%3]-y[h]*x[(h+1)%3]) for j,x in enumerate(v) for y in v[:j] for h in range(3)))
            ds = index(make(s-1,1).hnf())
            assert I and I*de==g*ds
            assert prev*factorial(s)**3%(ds*factorial(n+s))==0
            if results: assert results[-1]%I==0
            results.append(I)
        prev = de
    print(n,[v.bit_length() for v in results],flush=True)
if __name__=='__main__':
    for n in range(6,17):
        check(n,Q(577,1000))
