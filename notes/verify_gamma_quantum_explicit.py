from math import factorial,comb
from flint import fmpq as Q, fmpq_poly as Poly

x=Poly([0,1])


def check(J,n):
    h=J-n-1
    k=J+h+2
    q=Poly([Q(comb(J,j)*comb(J+h-j,h),factorial(j)) for j in range(J+1)])
    p=Poly([sum(q[j]*(-1)**(j-i)*factorial(j-i) for j in range(i,J+1)) for i in range(J+1)])
    assert not p[0]
    exp=Poly([Q((-1)**i,factorial(i)) for i in range(k+2)])
    ein=Poly([0]+[Q((-1)**(i+1),i*factorial(i)) for i in range(1,k+2)])
    v=exp*p-x*q*ein
    t=Poly([-v[i+1] for i in range(J+1)])
    rem=v+x*t
    assert all(not rem[i] for i in range(k)) and rem[k]
    for i in range(1,n+2):
        co=sum(q[j]*(-1)**(j+i)*factorial(j+i) for j in range(J+1))
        assert co==(0 if i<=n else factorial(J)//factorial(h))

    def deriv(a,b,c):
        return x*a.derivative()+a,x*b.derivative()-x*(b-a),x*c.derivative()+c-a

    a,b,c=deriv(q,p,t)
    u,v,w=deriv(a,b,c)
    det=q*(b*w-c*v)+p*(c*u-a*w)+t*(a*v-b*u)
    assert det==-x**k*Q(1,factorial(J)*factorial(h))
    H=[Q(0)]
    for j in range(1,2*J+1):
        H.append(H[-1]+Q(1,j))
    assert all(t[j]==q[j]*(2*H[j]+H[J+h-j]-2*H[J-j]) for j in range(J+1))
    C=2*H[J]+H[h]
    T=sum((-1)**j*factorial(j) for j in range(2*J))
    M=factorial(J)**2//factorial(h)
    for A,B,Z in [(q,p,t),(a,b,c),(u,v,w)]:
        for f in (A,B,Z-C*A):
            assert all((f[j]*factorial(J)).q==1 for j in range(f.degree()+1))
        assert ((B(1)-T*A(1))*factorial(J)/M).q==1
    return q,p,t


if __name__=='__main__':
    for J in range(1,27):
        for n in range(J):
            check(J,n)
    print('Passed 351 exact interpolation and determinant checks')

