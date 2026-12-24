from check_gamma_ein_horizontal_taylor import matrix,fmpq,fmpq_mat,primerange

def T(r,p):
    s=1
    for j in range(1,r):
        from math import comb
        s+=(comb(2*j,j)*(3*j*j+3*j+1)*pow(j*(j+1)**2,-1,p))
    return s%p

count=exceptions=0
for n in range(8,56):
    m=matrix(n)
    v=fmpq_mat(n,1)
    v[0,0]=1
    S=fmpq(1)
    for k in range(1,8):
        v=m*v/k
        S+=v[0,0]
        if k>=2:
            for p in primerange(n+1,2*n):
                a=T(p-n,p)
                assert (S.q%p**(k-1)==0)==(a!=0),(n,p,k)
                count+=1
                exceptions+=int(a==0)
print(count,exceptions)
