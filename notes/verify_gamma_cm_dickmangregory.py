from fractions import Fraction as Q
from math import factorial
N=96
q=Q(4,7)
def mul(x,y):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(N+1)]
def inv(x):
    y=[Q(1,x[0])]
    for i in range(1,N+1):
        y.append(-sum(x[j]*y[i-j] for j in range(1,i+1))/x[0])
    return y
def exp(x):
    y=[Q(1)]
    for i in range(1,N+1):
        y.append(sum(j*x[j]*y[i-j] for j in range(1,i+1))/i)
    return y
x=[Q(0)]+[Q(1,j) for j in range(1,N+1)]
d=inv([Q(1,j) for j in range(1,N+2)])
def S(k):
    # logarithmic derivative is ((1-z)^k-1)/((1-z)*x)
    from math import comb
    c=[Q((-1)**(i+1)*comb(k,i+1)) for i in range(N+1)]
    v=mul(mul(d,c),[Q(1)]*(N+1))
    return exp([Q(0)]+[v[j-1]/j for j in range(1,N+1)])
a,b,c=(S(k) for k in [1,2,3])
Y=mul(x,a)
Z=mul([Q(0),Q(1),Q(1,8)]+[Q(0)]*(N-2),exp([Q(0),-q]+[Q(0)]*(N-1)))
for s in [a,c,c,inv(b),inv(b),inv(b)]:
    Z=mul(Z,s)
count=0
for p in range(11,N):
    if any(p%j==0 for j in range(2,p)):continue
    for i in range(p,N+1):
        h,r=divmod(i,p)
        for seq in (Y,Z):
            u=factorial(h*p)*p**h*seq[i]-(-1)**h*seq[r]
            assert u.denominator%p and not u.numerator%p
            count+=1
print(Y[:5],Z[:5],count)
