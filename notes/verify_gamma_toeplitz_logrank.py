import mpmath as m
from sympy import primerange
m.mp.dps=42
errs=[]
for l in primerange(3,50):
 D=2*l
 for t in range(1,l,2):
  def dg(j):
   x=m.mpf((-t*j)%D)/D
   return m.digamma(x)+m.digamma(1-x) if x else -2*m.euler
  c=-D*sum((-1)**j*m.bernpoly(2,m.mpf(j)/D)*dg(j) for j in range(D))
  def F(j):return m.csc(m.pi*(j%l)/l)**2
  def K(j):return 4*F(2*j)-2*F(j)+F(j*pow(2,-1,l))
  r=m.euler+m.log(l)+2*m.log(2)/3-2*sum(K(t*j)*m.log(2*m.sin(m.pi*j/l)) for j in range(1,(l+1)//2))
  b=m.euler+m.log(D)-sum((m.sec(m.pi*t*j/D)**2 if j!=l else m.mpf(1)/3)*m.log(2*m.sin(m.pi*j/D)) for j in range(1,D))
  errs.append(max(abs(c-b),abs(c-r)))
print(len(errs),max(errs))
assert len(errs)==156 and max(errs)<m.mpf('1e-34')
