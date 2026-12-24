from math import factorial
from flint import fmpz_mat,fmpq

def residue(x,d):
    return int(x.p)*pow(int(x.q),-1,2**d)%2**d

def evaluate(h,d):
    n=2**h
    C=factorial(2*n-1)//factorial(n-1)
    unit=C//2**(n-1)
    assert unit%2==1
    P=fmpz_mat(n,n)
    I=fmpz_mat(n,n)
    for j in range(n):
        I[j,j]=1
        if j:
            P[j,j-1]=j
        for k in range(j,n):
            P[j,k]=n*(-1)**(k-j)
    T=-(P**n)-I*C
    v=fmpz_mat(n,1)
    v[0,0]=1
    u=sum(fmpq(n,i) for i in range(1,n+1))
    r=fmpq(0)
    for k in range(1,2*d+1):
        v=T*v
        z=fmpq((-1)**(k-1)*v[0,0],k*C**k)
        assert residue(z,(3*k+1)//2-((k&-k).bit_length()-1))==0
        r+=z+fmpq((-1)**(k-1)*(unit-1)**k,k)
    return residue(u,d),residue(r,d),residue(u-r,d)

if __name__=="__main__":
    for h in range(1,8):
        print(h,evaluate(h,12),flush=True)
