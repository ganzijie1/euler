from verify_gamma_quantum_pick_threshold import Q, S, coeffs
from math import factorial
from verify_gamma_quantum_mirror_pick import order


def test(n,Z,q):
    w=S([0,1])
    a=q-1
    X=Z(w*(-q*q*w/(1+a*w)).exp())
    I=S([Q(1,factorial(j)**2) for j in range(n+1)])
    left=w*(X/w).log().derivative()
    right=I(X)**2*(1-w)*(1-a*a*w)/(1+a*w)**2
    assert all(left[j]==right[j] for j in range(1,n+1))
    assert left[1]==2-q*q
    assert X[1]==1
    for p,_ in q.q.factor():
        p=int(p)
        for j in range(5,n+1):
            assert order(left[j],p)==order(Q(2*j,factorial(j-1)),p)+2*(j-1)*order(q,p)
    for j in range(1,min(24,n)):
        assert j*X[j+1]==sum(X[j+1-i]*right[i] for i in range(1,j+1))
    return next((j for j in range(1,n+1) if left[j]<=0 or left[j]>=1),None)


if __name__=="__main__":
    n=175
    Z=coeffs(n+2)
    for a in [110000,115000,115400,115430,115443,115444,115450,115500,116000]:
        q=Q(a,100000)
        print(q,test(n,Z,q),flush=True)
