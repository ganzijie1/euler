from math import factorial,comb,lcm,gcd,log
from flint import fmpz_mat
from sympy import primerange, factorint

def rows(n,N):
    primes=list(primerange(2,N+1))
    L=lcm(*range(1,N+1))
    F=factorial(N)
    fac=[factorint(i) for i in range(N+1)]
    for m in range(n,N+1):
        logs=dict.fromkeys(primes,0)
        harmonic=r=0
        for j in range(1,m+1):
            w=comb(m,j)*j**m*(-1)**(m-j)*(F//factorial(m))
            harmonic+=L//j
            r+=w*harmonic
            for p,b in fac[j].items():
                logs[p]+=b*w
        yield [logs[p]//p**n for p in primes]+[r,1]

def index(n,N):
    M=fmpz_mat(list(rows(n,N)))
    H=M.hnf()
    t=M.ncols()-2
    assert H[t+1,t+1] and H[t,t]
    D=factorial(N)*lcm(*range(1,N+1))
    return int(H[t+1,t+1]),int(H[t,t]//gcd(H[t,t],D))

if __name__=='__main__':
    for N in range(12,81,4):
        a,b=index(N//2,N)
        print(N,a,b,round(log(a*b)/N,4),flush=True)
