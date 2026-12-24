from math import prod
from flint import fmpz_poly as Poly
from sympy import nextprime

X=Poly([0,1])
count=0
for p in [5,7,11,13,17,19]:
    for R in [2,3,4,5]:
        P=p*p
        V=prod(Poly.cyclotomic(i) for i in range(1,R+1) if i%p)
        coeff=[0]*(P*V.degree()+1)
        coeff[::p]=(V**p).coeffs()
        U=(X-1)**R
        quotient,rem=divmod(Poly(coeff),U)
        assert not rem
        C=U*Poly([int(x+P//2)%P-P//2 for x in quotient.coeffs()])
        T=int(nextprime(C.degree()+2*p*P+1))
        w=pow(T,-1,P)
        def lp(n):
            return (-p*((pow(n,p-1,P)-1)//p))%P
        morita=[0]
        for i in range(1,P):
            morita.append((morita[-1]+(lp(i) if i%p else 0))%P)
        def values(r):
            cm=local=0
            for j,c in enumerate(C.coeffs()):
                k=j+P*r
                c=int(c)
                assert c*k%P==0
                cm+=T*c*(k-((1+T*w)*k)%(P*T))//(P*T)
                if k%P==0:
                    local+=T*c*morita[(k//P*w)%P]
                else:
                    u=k//p if k%p==0 else k
                    local+=(c*k//P)*(lp(u)-lp(T)-1)
            assert (local-cm)%p==0
            return cm,local%P
        pairs=[values(r) for r in range(2*p)]
        assert len(set(cm for cm,_ in pairs))==1
        assert pairs[0][0]%p!=0
        diff=[(pairs[r+p][1]-pairs[r][1])%P for r in range(p)]
        harmonic=[sum(pow(i,-1,p) for i in range(1,k+1))%p for k in range(p)]
        for r in range(p):
            expected=p*sum(int(c)*harmonic[(i+r)*w%p] for i,c in enumerate(V.coeffs()))
            assert (diff[r]-expected)%P==0
            count+=1
        assert any(diff)
print(count,'paired shifts')
