from math import comb
from sympy import primerange

def residue(p,j):
    if j==0:
        return 0
    while j%p==0:
        j//=p
    return -((pow(j,p-1,p*p)-1)//p)%p

def diff(p,b,a,P):
    n=a*P
    w=1
    s=0
    for i in range(n+1):
        j=b*P+i
        s+=(-1)**(n-i)*w*j*residue(p,j)
        w=w*(n-i)//(i+1)
    assert s%P==0
    return s//P%p

count=0
for p in primerange(5,300):
    d=(p-1)//2
    a=2*(d//2)+1
    b=next(b for b in range(-d,d-a+1) if diff(p,b,a,1))
    P=1
    while P*a<3500:
        assert diff(p,b,a,P)==diff(p,b,a,1)
        count+=1
        P*=p
print(count,'local difference tests')
