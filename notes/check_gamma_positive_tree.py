from math import comb, factorial
from flint import fmpq as Q

def v(a):
    def w(x):
        x=int(x)
        return (x&-x).bit_length()-1
    return w(a.p)-w(a.q) if a else 10**9

q=[Q(1),Q(5,4)]
for k in range(1,360):
    q.append(2*(k+1)*q[k]-k*k*q[k-1]+Q(1,(k+2)**2))

q=[x-Q(1,(i+1)**2) for i,x in enumerate(q)]
b=[]
vals=[]
for n in range(len(q)):
    y=sum(factorial(i)*comb(n,i)*comb(i,n-i) for i in range((n+1)//2,n+1))
    assert v(Q(y))>=n//2
    if n:
        z=2*(-1)**(n-1)*sum(Q((-1)**j*b[j],n-j) for j in range(n))
        assert v(q[0]-z)>=n//2-2*(n+1).bit_length()-3
        vals.append((v(q[0]),n))
    b.append(y)
    q=[y-x for x,y in zip(q,q[1:])]
print(len(vals),sorted(vals,reverse=True)[:10])
