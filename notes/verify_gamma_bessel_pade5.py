from flint import fmpq as Q, fmpq_poly as Poly, fmpq_mat as Mat
from math import factorial as fac, comb, lcm
x=Poly([0,1])
def newton(R):
    a=b=0
    for i in range(R.degree()//2+1):
        a+=R(i)
        R=(R-R(i))//(x-i)
        b+=R(i)
        R=(R-R(i))//(x-i)
    assert not R
    return a,b
def interpolate(values,start):
    F=Poly([1])
    result=Poly([])
    while values:
        result+=values[0]*F
        values=[b-a for a,b in zip(values,values[1:])]
        F=F*(x-start)/(1+F.degree())
        start+=1
    return result
def matrix(n):
    m=2*n
    H=[Q(0)]
    for k in range(1,5*n+2):
        H.append(H[-1]+Q(1,k))
    rows=[]
    for j in range(m-4,m+1):
        R=Poly([])
        term=Poly([fac(m)])
        for i in range(j+1):
            R+=(-1)**j*comb(n+j+1,j-i)*comb(m,i)*term
            term=term*(x+i+1)/(i+1)
        der=R.derivative()
        def val(k):
            return H[k]*R(k)-der(k)/2
        P=interpolate([-val(k) for k in range(n+1,3*n+2)],n+1)
        assert all(P(k)+val(k)==0 for k in range(n+1,5*n-2))
        A=-sum((P(k)+val(k))/fac(k)**2 for k in range(n+1))
        row=[A,*newton(P),*newton(R)]
        L=2*lcm(*range(1,5*n+1))
        assert all((v*L).q==1 for v in row)
        rows.append(row)
    return Mat(rows)
for n in range(2,21):
    assert matrix(n).det()!=0
print('five rows verified through 20')
