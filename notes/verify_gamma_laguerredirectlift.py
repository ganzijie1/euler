from fractions import Fraction as F
from sympy import primerange
q=[1,2]
v=[0,2]
t=[F(1),F(5,4)]
for k in range(2,601):
 q.append(2*k*q[-1]-(k-1)**2*q[-2])
 v.append(2*k*v[-1]-(k-1)**2*v[-2]+2*q[k-1]-2*(k-1)*q[k-2])
 t.append(2*k*t[-1]-(k-1)**2*t[-2]+F(1,(k+1)**2))
count=0
for p in primerange(3,600):
 h=0
 for d in range(1,min(p,600//p+1)):
  h=(h+pow(d,-1,p))%p
  for r in range(min(p-1,601-d*p)):
   n=d*p+r
   if q[r]%p:continue
   delta=t[n]-t[r]-2*h*(q[r]//p+d*v[r])
   assert delta.numerator%p==0 and delta.denominator%p,(p,d,r)
   count+=1
   if t[n].numerator%p==0:print(p,d,r,n)
print(count)
