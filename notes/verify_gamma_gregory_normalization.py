from flint import fmpq_poly as Poly, fmpq as Q
from math import factorial, lcm


def run(limit):
    x=Poly([0,1])
    binom=Poly([1])
    A=Poly([])
    mean=Q(0)
    L=J=1
    h=[Q(1)]
    for n in range(1,limit+1):
        h.append(-sum(h[n-i]/(i+1) for i in range(1,n+1)))
        binom=binom*(x-n+1)/n
        primitive=binom.integral()
        previous=A
        A=A+(-1)**(n-1)*(primitive-primitive(x-1))/n
        mean+=h[n]*(n-1)/n
        assert A.integral()(1)==mean
        assert n*A.derivative()-(n-x)*previous.derivative()==1
        assert A(1)==-sum(h[k]/k for k in range(1,n+1))
        if n==2:
            assert mean==Q(-1,24)
        L=lcm(L,n+1)
        J=lcm(J,int((h[n]/n).q))
        D=factorial(n)*L
        assert all((v*factorial(n)).q==1 for v in A.derivative())
        assert all((v*D).q==1 for v in A-mean)
        assert all((v*lcm(D,J)).q==1 for v in A)
    print('verified through',limit)


if __name__=='__main__':
    run(100)
