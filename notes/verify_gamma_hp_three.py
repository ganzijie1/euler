"""Exact coefficient ranks, interpolation matrices and logarithmic contacts."""
from flint import fmpq as Q, fmpq_mat as Mat
from math import comb, factorial, lcm

def harmonics(n):
    H = [Q(0)]
    for j in range(1,n+1):
        H.append(H[-1]+Q(1,j))
    return H

def check(n,m,c):
    N = n+m
    a,b = m+1,3*m+2
    H = harmonics(N)
    w = [comb(n,k)**2*factorial(k) for k in range(n+1)]
    U = [v*(2*H[n-j]-H[j]-c) for j,v in enumerate(w)]
    V = [j*u+w[j] for j,u in enumerate(U)]
    def entry(Y,j):
        return Y[j] if 0<=j<=n else 0
    A = Mat([[entry(Y,j-i) for i in range(m+1) for Y in (U,V)] for j in range(a,b+1)])
    D = [H[j-a]-H[b-j]+2*H[N-j]-H[j]-c for j in range(a,b+1)]
    assert min(D)>0 and A.det()!=0
    K = Mat([[D[j-a] if j==k else Q(1,j-k) for k in range(a,b+1)] for j in range(a,b+1)])
    om = [(-1)**(b-j)*factorial(b-j)*factorial(j-a) for j in range(a,b+1)]
    def R(i,j):
        if j-i>n: return Q(0)
        return Q(w[j-i],comb(N,j)**2*factorial(j))
    T = Mat([[R(i,j)*(j-i)**h/om[j-a] for i in range(m+1) for h in (0,1)] for j in range(a,b+1)])
    B = K*T
    for j in range(a,b+1):
        for i in range(2*m+2):
            assert B[j-a,i]*om[j-a]*comb(N,j)**2*factorial(j)==A[j-a,i]

def log_check(r):
    H = harmonics(r)
    L = lcm(*range(1,r+1))
    B = [L*factorial(r)*comb(r,i)**2 for i in range(r+1)]
    A = [-2*(H[i]-H[r-i])*B[i] for i in range(r+1)]
    assert all(a.denominator==1 and int(a)%factorial(i)==0 for i,a in enumerate(A))
    for k in range(2*r+2):
        v = sum(a*i**k+(k*b*i**(k-1) if k else 0) for i,(a,b) in enumerate(zip(A,B)))
        assert (v==0)==(k<2*r+1)

if __name__=='__main__':
    for m in range(21):
        for c in [Q(0),Q(577,1000)]:
            check(3*m+20,m,c)
    for r in range(1,41):
        log_check(r)
    print('42 exact matrix comparisons and 40 logarithmic contacts verified')
