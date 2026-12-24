"""Two independent formulas for the rows at (0,0;n,n,2n)."""
from sympy import Matrix,eye,Rational as Q
from math import factorial as f,log
def transfer(B,i):
    a,b,c=B
    D=Matrix([[0,1,0],[0,0,1],[a*b*c-1,-a*b-b*c-a*c-2,a+b+c-1]])
    A=B[i]*eye(3)-D
    B[i]+=1
    return A.inv()
p=Matrix([[1,1,0]])
q=Matrix([[1,1,1]])
B=[0,0,0]
H=eye(3)
h=[Q(0)]
for i in range(1,201):
    h.append(h[-1]+Q(1,i))
for n in range(1,101):
    for idx in [0,1,2,2]:
        H=H*transfer(B,idx)
    W=Matrix.zeros(1,3)
    Y=Matrix.zeros(1,3)
    for i in range(n+1):
        m=i-n
        w=Q(1,f(i)**2*f(n+i)*f(n-i)**2)
        P=Matrix([[m*m+4*n*m+5*n*n+1-m,1-4*n-m,1]])
        P1=Matrix([[2*m+4*n-1,-1,0]])
        W+=w*P
        Y+=w*((2*h[i]+h[n+i]-2*h[n-i])*P-P1)
    assert W==q*H and Y==p*H
    if n in (10,30,50,60,80,100):
        v=H[:,2]
        print(n,float(sum(v)/v[0]),float(Y[2]/W[2]),round(log(int((Y[2]/W[2]).q)),3))
print('100 exact two-row checks')

