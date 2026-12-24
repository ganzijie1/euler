from math import lcm,comb
from check_gamma_pade_legendre import coeff, correction,Q


def check(limit=36):
    count=exception=predicted=0
    for r in range(1,limit+1):
        q,u = coeff(r)
        D=lcm(*(int(x.denominator) for x in q))
        values = [int(x*D) for x in q]
        samples = [(N,correction(q,u,N)) for N in range(1,21)]
        harmonic = sum(Q(1,j) for j in range(1,r+1))
        for N,F in samples:
            assert (F-(-1 if N%2==0 else 1)*harmonic/2).denominator%2
            assert int(F.denominator)&-int(F.denominator) == 1<<r.bit_length()
        for p in (3,5,7,11,13,17,19,23,29,31,43,59,79):
            d=(p-1)//2
            L,a=divmod(r,d)
            m=min(a,d-1-a)
            def residue(x):
                return int(x.numerator)*pow(int(x.denominator),-1,p)%p
            for k in range(m):
                assert sum(values[i]*residue(u[k+i]) for i in range(m+1))%p==0
            H = sum((Q(1,j) for j in range(1,L+1)),Q(0))
            for i,c in enumerate(values):
                j,b=divmod(i,d)
                expected = 0
                if b<=min(a,d-1-a):
                    expected = values[b]*(-1)**((1+d)*j)*comb(L,j)*comb(L+j,j)
                assert (c-expected)%p==0
            for N,F in samples:
                z = -N*N
                den = sum(x*z**i for i,x in enumerate(values))
                error = (F-(2 if N%p else -2)*H/p)*den
                assert error.denominator%p!=0
                exception += den%p==0
                if den%p==0:
                    B=sum(values[j]*sum(u[i]*z**(j-1-i) for i in range(j)) for j in range(1,m+1))
                    assert (residue(error)*((-1)**L if N%p else 1)+residue(B))%p==0
                    predicted += residue(B)!=0
                count+=1
    print(count,"values including",exception,"exceptional evaluations with",predicted,"nonzero residues")


if __name__=='__main__':
    check()
