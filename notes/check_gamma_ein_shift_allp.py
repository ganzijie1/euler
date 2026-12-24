from math import factorial
from flint import fmpq, fmpz_mat

def logunit(u,p,d):
    v=u**(p-1)-1
    return sum(fmpq((-1)**(k-1)*v**k,k*(p-1)) for k in range(1,2*d+1))

def level(p,h,d):
    n=p**h
    c=factorial(2*n-1)//factorial(n-1)
    P=fmpz_mat(n,n)
    for i in range(n):
        if i:
            P[i,i-1]=i
        for j in range(i,n):
            P[i,j]=n*(-1)**(j-i)
    R=(-1)**(n+1)*(P**n)
    for i in range(n):
        R[i,i]-=c
    u=c//p**((n-1)//(p-1))
    v=fmpz_mat(n,1)
    v[0,0]=1
    b=logunit(u%(p**d),p,d)
    for k in range(1,2*d+1):
        v=R*v
        b+=fmpq((-1)**(k-1)*v[0,0],k*c**k)
    a=sum(fmpq(n,i) for i in range(1,n+1))-b
    return int(a.p)*pow(int(a.q),-1,p**d)%p**d

def direct(p):
    a=[fmpq(1)]
    for i in range(1,64*p+1):
        a.append((-a[-1]-(a[i-p] if i>=p else 0))/i)
    b=sum(a[p*i]*(-p)**i*factorial(i-1)/(p-1) for i in range(1,65))
    return int(b.p)*pow(int(b.q),-1,p**5)%p**5

for p,H in [(2,6),(3,4),(5,3),(7,2),(11,2)]:
    d=H+5
    old=level(p,0,d)
    for h in range(1,H+1):
        y=level(p,h,d)
        assert (old-y)%p**(h-1)==0
        l=(old-y)//p**(h-1)*pow(p-1,-1,p**5)%p**5
        target=direct(p)
        assert (l-target)%p**min(h,5)==0
        print(p,h,l,target,flush=True)
        old=y
