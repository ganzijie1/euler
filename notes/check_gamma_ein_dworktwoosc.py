import sympy as s
v,h=s.symbols('v h')
W=[s.Integer(1)]
for j in range(5):
    W.append(s.expand((-1)**j*s.integrate((v*v*W[j]/4-W[j].diff(v,2))/2,(v,0,v))))
print(W)
E=s.exp(v*v/4)
top=0
bottom=0
for j in range(4):
    p=(E*W[j]/v)
    f=s.series(p,v,0,6).removeO()-(1/v if j==0 else 0)
    for k in range(1,5-j):
        a=(1 if j%2==0 else -s.I)*(-1)**(k-1)/s.I**k
        top+=a*h**(k+j)*p.diff(v,k-1).subs(v,1)/s.exp(s.Rational(1,4))
        bottom-=s.re(a)*h**(k+j)*f.diff(v,k-1).subs(v,0)
m=1/(2*h**2)-s.Rational(1,4)
print(s.expand(top),bottom)
print(s.series(s.log(2*h*h*m)+1/(2*m)-1/(12*m*m)+2*bottom,h,0,6))
sin,cos=-s.expand(top).coeff(s.I),s.expand(top).subs(s.I,0)
t=s.series(s.atan(-cos/sin),h,0,5)
print(t)
a=t.coeff(h,1)
b=t.coeff(h,3)
print('shift',a-1/s.Integer(4),'inverse square',s.simplify(b-a**2/2))
r,u=s.symbols('r u')
A,B,D=[v-1/v for v in (r,u,r*u)]
assert s.cancel((D**2-A**2-B**2)**2-4*A**2*B**2-A**2*B**2*D**2)==0

import mpmath as mp
mp.mp.dps=60
f,g,rm=mp.mpf(1),mp.mpf(0),mp.mpf(0)
for j in range(1,100001):
    rm+=g/j
    if j in (100,1000,10000,100000):
        x=mp.sqrt(2*j+mp.mpf('0.5'))
        w=mp.sin(x)*(1/x-1825/(1152*x**3))+mp.cos(x)*(-13/(24*x**2)+1957577/(414720*x**4))
        err=(rm+mp.euler+mp.log(2))/(2*mp.exp(mp.mpf('0.25')))-w
        print(j,mp.nstr(err,9),mp.nstr(x**5*err,9))
    f,g=g,(4*j*g-2*j*f)/(2*j+1)
