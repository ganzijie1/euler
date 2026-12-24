from math import comb,factorial,isqrt
from sympy import factorint,primerange,isprime
from flint import fmpz_mat
def check(N):
    rows=[]
    for a in range(2,N+1):
        if isprime(a):continue
        v=[0]*(N+1)
        v[a]=1
        for q,e in factorint(a).items():v[q]=-e
        v[1]=-sum(v)
        rows.append(v)
    C=fmpz_mat(rows)
    J=fmpz_mat([[(-1)**i*comb(a,i) for i in range(1,N)] for a in range(N+1)])
    H,U=(C*J).hnf(transform=True)
    E=U*C
    tests=[0,0,0,0]
    for i,R in enumerate(H.tolist()):
        r=next(j+1 for j,u in enumerate(R) if u)
        g=int(R[r-1])
        for t in range(2,N//(r+1)+1):
            assert (t**r-1)%g==0
        for q in primerange(max(3,isqrt(N)+1),N+1):
            if r%(q-1):continue
            tests[0]+=1
            assert g%q==0
            if 2*q>N and r==q-1:
                assert g%(q*q)==0
                tests[1]+=1
            b=r//(q-1)
            if b>q-2:continue
            mod=q**(b+1)
            val=0
            for a in range(q,N+1,q):
                u=pow(a//q,q-1,mod)-1
                val+=int(E[i,a])*sum((-1)**(j-1)*pow(u,j,mod)*pow(j,-1,mod) for j in range(1,b+1))
            assert (b*val-(-1)**b*factorial(r)*g)%mod==0
            tests[2]+=1
            tests[3]+=int(val%mod!=0)
    return tests
if __name__=='__main__':
    print(list(map(sum,zip(*(check(n) for n in (15,20,30,40,50,60,80,100))))))
