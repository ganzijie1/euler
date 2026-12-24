from fractions import Fraction as F
from math import factorial,comb
q=F(577,1000)
c=2/(3-2*q)
H=lambda j:sum(F(1,i) for i in range(1,j+1))
M=lambda k:F(factorial(k+2))*c/(2*(k+c))
def lower(d,b=1):
 B=lambda k:(d-k)*comb(d,k)**2*b**(d-k)
 u=M(d)+sum(B(k)*M(k)*(2*H(k)-2*H(d-1-k)-F(1,d-k)-H(k+2)+q+1/(k+c)) for k in range(d))
 v=sum(B(k)*M(k) for k in range(d))
 return u,v,q-u/v
u,v,bound=lower(8)
assert u<0 and bound>F(577066,1000000)
print(float(bound))
u,v,bound=lower(5,2)
log2_up=2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(10))+F(18,8*21*3**21)
assert bound-log2_up>F(577031,1000000)
print(float(bound-log2_up))
