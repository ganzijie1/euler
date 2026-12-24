from verify_gamma_sondow_bishift import matrix
from verify_gamma_sondow_cubic import rows
from math import lcm,log,gcd,isqrt,prod
from sympy import primerange
from flint import fmpz_mat


def image(n):
    V=matrix(n,n)
    u=rows(n,0)[0]
    D=lcm(*range(1,4*n+1))
    H=[0]
    for i in range(1,4*n+1):
        H.append(H[-1]+D//i)
    k=0
    for t in range(n+1):
        c=[v*u[i-t] for i,v in enumerate(u) if i>=t]
        for j in range(n-t+1):
            V[k].extend([sum(c),sum(v*H[i+t+j] for i,v in enumerate(c))])
            k+=1
    out=[list(map(int,row[-2:])) for row in fmpz_mat(V).hnf().tolist()
         if not any(row[:-2]) and any(row[-2:])]
    (a,b),(z,d)=out
    assert z==0 and a>0 and d>0
    return a,b,d,D


if __name__=='__main__':
    for n in (4,6,8,10,12,16,20,24,30,36,42,48):
        a,b,d,D=image(n)
        forced=prod(p**((2*n-1)//(p-1)) for p in primerange(isqrt(4*n)+1,2*n+1))
        assert a%forced==0
        print(n,round(log(a)/n,5),round(log(d)/n,5),round(log(gcd(D,d))/n,5),
              round(log(gcd(gcd(a*D,b),d))/n,5),flush=True)
