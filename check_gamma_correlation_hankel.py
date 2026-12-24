"""Compute formal partial quotient degrees by modular Euclidean division."""
from flint import nmod_poly,fmpq,fmpz,nmod_mat


def coefficients(n,p):
    c = [0]*(2*n+1)
    c[1] = 1
    c[2] = -pow(2,-1,p)
    for j in range(1,n+1):
        b = fmpq.bernoulli(2*j)/(2*j)
        t = int(b.p)*pow(int(b.q),-1,p)%p
        c[2*j] = (c[2*j]-2*t)%p
        if 4*j<=2*n:
            c[4*j] = (c[4*j]+t)%p
    return c


def check(n,p):
    assert fmpz(p).is_prime()
    c = coefficients(n,p)
    assert (3*c[2]+2)%p==0 and (10*c[4]-1)%p==0
    for k in range(1,min(25,n)+1):
        assert nmod_mat([[c[i+j+1] for j in range(k)] for i in range(k)],p).det()
    a = nmod_poly([0]*(2*n)+[1],p)
    b = nmod_poly(c[::-1],p)
    prev,current = 0,1
    for j in range(n):
        v,r = divmod(a,b)
        if v.degree()!=1:
            print('first exceptional degree',j+1,v.degree())
            return
        prev,current = current,(int(v[0])*current+prev)%p
        assert current!=0,(j+1,p)
        a,b = b,r
    print('prime',p,'normal through',n,'final leading coefficient',a.leading_coefficient(),'Q(0)',current)


if __name__=='__main__':
    for prime in (1000000007,1000000009):
        check(1024,prime)
