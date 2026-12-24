from math import isqrt
from flint import fmpz,fmpz_mat


def excluded(D,primes,M,three):
    high=[q for q in primes if D<q<=2*D]
    Q=fmpz(1)
    for q in high:
        Q*=q
    residue=fmpz(0)
    mod=fmpz(1)
    for q in high:
        t=q*q
        residue+=mod*((int((M*(Q//q)-residue)%t)*pow(int(mod%t),-1,t))%t)
        mod*=t
    for q in primes:
        if D//3<q<=D:
            residue+=mod*((int((2*(M//q)*Q-residue)%q)*pow(int(mod%q),-1,q))%q)
            mod*=q
    X=120*M
    A=20*three
    mat=fmpz_mat([[Q*X,residue*A],[0,mod*A]])
    basis=mat.lll()
    # Gauss reduction with integer rounding to certify the shortest norm.
    u,v=basis.tolist()
    def dot(a,b):
        return a[0]*b[0]+a[1]*b[1]
    while True:
        if dot(v,v)<dot(u,u):
            u,v=v,u
        t=dot(u,u)
        if 2*abs(dot(u,v))<=t:
            break
        c=(2*dot(u,v)+t)//(2*t)
        v=[v[i]-c*u[i] for i in (0,1)]
    assert abs(u[0]*v[1]-u[1]*v[0])==Q*X*mod*A
    return t>2*(X*A)**2


def scan(limit):
    sieve=[True]*(2*limit+1)
    for k in range(2,isqrt(2*limit)+1):
        if sieve[k]:
            for j in range(k*k,len(sieve),k):
                sieve[j]=False
    primes=[q for q in range(2,len(sieve)) if sieve[q]]
    M=three=fmpz(1)
    fails=[]
    for D in range(1,limit+1):
        M=M.lcm(D)
        three*=3
        if D>=200 and not excluded(D,primes,M,three):
            fails.append(D)
    print(limit,len(fails),fails[:20])


if __name__=='__main__':
    scan(1000)
