from flint import fmpq,fmpq_mat
from sympy import primerange
from math import comb

def matrix(n):
    m=fmpq_mat(n,n)
    h=sum(fmpq(1,i) for i in range(1,n+1))
    for i in range(n):
        if i:
            h+=fmpq(1,n+i)
        m[i,i]=h
        for j in range(i):
            m[j,i]=fmpq((-1)**(i-j),i-j)
            m[i,j]=-m[j,i]*fmpq(comb(n+j,j),comb(n+i,i))
    return m

if __name__=="__main__":
    count=exceptions=0
    for n in range(9,61):
        m=matrix(n)
        for i in range(n):
            m[i,i]-=fmpq(3,5)
        v=fmpq_mat(n,1)
        v[0,0]=1
        u,y=1,2
        S=fmpq(1)
        for k in range(1,min(15,n//2)+1):
            v=m*v/k
            S+=v[0,0]
            u,y=y,5*y-8*u
            for p in primerange(max(n//2+1,7),n):
                assert (S.q%p**k==0)==(u%p!=0)
                assert S.q%p**(k+1)!=0
                count+=1
                exceptions+=int(u%p==0)
    print(count,exceptions)
