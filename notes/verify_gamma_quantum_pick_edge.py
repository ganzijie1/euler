from verify_gamma_quantum_pick_threshold import Q,S,coeffs
from flint import fmpz_poly as Poly
from math import factorial


def signs(q,Z,N):
    z = S([0,1])
    B = Z(z*(-q*z).exp()/(q-(q-1)*z))
    H = B(z*(2-z))
    def obs(P):
        return sum(P[i]*B[i+1] for i in range(P.degree()+1))
    x = Poly([0,1])
    u,v = Poly([0]),Poly([1])
    first = [None,None]
    for n in range(1,N+1):
        def count(l):
            return max(0,n-abs(l))**2 if l<0 else sum(max(0,min(n-1,i+l)-abs(i-l)+1) for i in range(n))
        P = sum((count(l)+count(l-1))*H[2*l-1] for l in range(1,2*n))
        if n<=5:
            direct = sum((count(l)+count(l-1))*sum(
                (x**(j-1))*phi_coeff(2*l-1,j) for j in range(l,2*l))
                for l in range(1,2*n))
            assert P==obs(direct)
        T = obs((1-x)*x**3*v**6)
        if P<0 and not first[0]:
            first[0]=n
        if T<0 and not first[1]:
            first[1]=n
        u,v = v,2*(2*x-1)*v-u
    print(q,first,flush=True)


def phi_coeff(m,j):
    from math import comb
    return (-1)**(m-j)*comb(j,m-j)*2**(2*j-m)


if __name__=="__main__":
    a = Q(0)
    for j in [1,2]:
        r = 4*j
        moment = Q(2,r+1)-Q(3,2*r+4)+Q(2*(2**r-1),r)-Q(2*(2**(r+1)-1),r+1)+Q(2**(r+2)-1,2*(r+2))
        a += (-324)**j*moment/factorial(r)
    assert a<-3
    print(a)
    N = 30
    Z = coeffs(6*N+3)
    for a in (115000,115400,115430,115443,115444,115450,115500,116000):
        signs(Q(a,100000),Z,N)
