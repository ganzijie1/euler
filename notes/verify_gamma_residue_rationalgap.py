from fractions import Fraction as F
from math import gcd
def H(n): return sum((F(1,i) for i in range(1,n+1)),F())
def U(s):
 h=lambda n:H(n)-F(1,2*n)
 return 2*((s+1)*h(s+1)-s*h(s))-s*s*h(s*s)+2*s*(s+1)*h(s*(s+1))-(s+1)**2*h((s+1)**2)
for b in range(1,12):
 a=b//2
 vals=[]
 for s in range(20,101):
  u=U(s); su=s*u; A=su.numerator//su.denominator+1
  vals.append(s*(A-s*F(a,b)))
 assert min(vals)>0
 print(a,b,min(vals),float(min(vals)/(20/b)))
print('passed')
