from math import comb, factorial, gcd, lcm

from flint import fmpz_mat, fmpz_poly
import mpmath as mp
mp.mp.dps=150
for j,l,d in [(5,3,32),(10,6,49),(15,8,76),(23,10,103)]:
    n=j+l+1+(d+1)//2
    D=lcm(*range(1,2*n+1))**2
    M=2**(n//2)
    P,Q=[D,5*D//4],[1,2]
    for k in range(1,2*n-2):
        P.append(2*(k+1)*P[k]-k*k*P[k-1]+D//(k+2)**2)
        Q.append(2*(k+1)*Q[k]-k*k*Q[k-1])
    y=fmpz_poly([(-1)**i*comb(j,i)*factorial(j)//factorial(i) for i in range(j+1)])
    c=list(map(int,(y*y).coeffs()))
    def moments(v):
        return [sum(t*v[i+2*l+r] for i,t in enumerate(c)) for r in range(d+1)]
    a,b=moments(P),moments(Q)
    K=10000*n
    rows=[[int(i==r) for i in range(d+1)]+[K*(a[r]%(D*M)),K*(b[r]%M)] for r in range(d+1)]
    rows+=[[0]*(d+1)+[K*D*M,0],[0]*(d+1)+[0,K*M]]
    u=min((list(map(int,row)) for row in fmpz_mat(rows).lll().tolist()), key=lambda v:max(map(abs,v)))
    assert u[-2:]==[0,0] and 0<max(map(abs,u))<=n
    if next(t for t in reversed(u) if t)<0:
        u=[-t for t in u]
    A=sum(t*z for t,z in zip(u,a))
    B=sum(t*z for t,z in zip(u,b))
    assert A%(D*M)==B%M==0 and B>0
    A//=D
    err=mp.mpf(A)/B-mp.euler
    assert err>0
    print(n,max(map(abs,u)),B.bit_length(),M.bit_length(),gcd(A,B).bit_length(),float(-mp.log(err)/mp.sqrt(n)))
