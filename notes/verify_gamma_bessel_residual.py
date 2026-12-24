from sympy import symbols,cancel,Poly,Matrix,expand
from verify_gamma_bessel_five import P

x=symbols('x')
def a(y):
    return 2*y+1
def b(y):
    return 8*y*y+8*y-45

u=[5/(a(x)*a(x+1)*b(x)),
   -(2*x-3)*(88*x*x+392*x+369)/(a(x)*a(x+1)*a(x+2)*b(x)*b(x+1)),
   6*(2*x+9)*(8*x*x+24*x+11)/(a(x+1)*a(x+2)*a(x+3)*b(x+1)*b(x+2))]
u+= [z.subs(x,-x-5) for z in reversed(u)]
p=[P(x+i-3) for i in range(6)]
lead=[]
assert cancel(sum((-1)**i*z*((x+i)**3-6*(x+i)) for i,z in enumerate(u)))==0
assert cancel(u[5]*p[5][5]+5*(x+6)*(x+7))==0
for j in range(11):
    v=cancel(sum(u[i]*p[i][j-i] for i in range(6) if 0<=j-i<6))
    assert Poly(v,x).degree()<=6
    assert Poly(v,x).domain.is_ZZ
    lead.append(Poly(v,x).nth(6))
print(lead,sum(map(abs,lead)))
den=1
for i in range(5):
    den*=a(x+i)*b(x+i)
R=[]
for j in range(8):
    r=Poly(cancel(den*sum(z*(x+i)**j for i,z in enumerate(u))),x)
    print(j,r.degree(),r.LC())
    R.append([r.nth(i) for i in range(16)])
assert Matrix([R[1],R[3],R[5]]).rank()==3 and all(not R[i][-1] for i in [1,3,5])
assert Matrix([[sum((-1)**i*z.subs(x,t)*(t+i)**j for i,z in enumerate(u))
                for j in range(3)] for t in (4,5,6)]).det()!=0
assert Matrix([[sum((-1)**i*z.subs(x,t)*(t+i)**j for i,z in enumerate(u))
                for j in range(5)] for t in range(4,11)]).rank()==4
for j,c in enumerate([122880,270336,196608,49152]):
    q=Poly(sum(t*(2*i-5)**j for i,t in enumerate(p[0])),x)
    assert q.degree()==7+j and q.LC()==2**j*c
print('OK')
