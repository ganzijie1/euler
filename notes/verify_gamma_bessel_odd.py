from sympy import symbols,Rational as Q,Poly,summation,expand,factor,binomial,Matrix
from check_gamma_bessel_period import pair
from mpmath import mp

i,j=symbols('i j')
u,w=symbols('u w')  # mu, Delta
a=symbols('a')
b=Q(1,2)
m=[1,u]
h=[0,(1-1/a**2)/2]
for k in range(10):
    m.append(sum(binomial(k,t)*m[t] for t in range(k+1))/4)
    h.append(sum(binomial(k,t)*h[t] for t in range(k+1))/4+m[k+1])
def ev(f,L=m):
    return sum(t*L[d] for (d,),t in Poly(f,i).terms())
g=[0]
p=[1]
l=[-2*w]
A=[]
B=[]
for k in range(1,6):
    g.append(2*summation(((j+b)/2+Q(1,4))**k-(j+b)**k,(j,0,i-1)))
    p.append(expand(sum(g[t]*p[k-t] for t in range(1,k+1))/k))
    v=((i+b)**k/2**k-i**k)/k
    for d,c in [(2,Q(1,24)),(4,Q(-7,960))]:
        if d<=k:
            v+=c*binomial(k-1,d-1)*(i**(k-d)-(i+b)**(k-d)/2**k)
    l.append(expand(2*v))
for k in range(6):
    s=sum(p[j]*l[k-j] for j in range(k+1))
    A.append(expand(ev(s)-2*ev(p[k],h)))
    B.append(expand(ev(i*s+p[k])-2*ev(i*p[k],h)))
def prod(L,R,k):
    return sum((-1)**j*L[k-j]*R[j] for j in range(k+1))
C=[factor(a*a*(prod(A,A,k)+b*(prod(A,B,k-1)-prod(B,A,k-1)))/2) for k in range(6)]
assert all(C[k]==0 for k in (1,3,5))
print(C[::2])
coeff=Matrix(C[::2])
assert factor(Matrix.hstack(coeff.diff(w,2),coeff.diff(w),coeff).det())==-Q(3,256)
mp.dps=560
I=mp.besseli(0,2)
t=mp.besseli(0,1)
def H(x):
    return sum(mp.harmonic(j)*mp.mpf(x)**j/mp.factorial(j)**2 for j in range(250))
R=H(1)/I
delta=mp.log(2)+H(0.25)/t-R
cs=[I*mp.mpf(str(c.evalf(80,subs={a:t,u:mp.besseli(1,1)/(2*t),w:delta}))) for c in C[::2]]
for n in (10,20,40,60):
    d,v=pair(n)
    N=n+mp.mpf('0.5')
    err=2*d*(R-2*mp.harmonic(n))-v-sum(c/N**(2*i+1) for i,c in enumerate(cs))
    print(n,mp.nstr(err*N**7,16))
