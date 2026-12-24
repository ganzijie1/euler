"""Test integral coinvariants, connecting cocycle, and cyclotomic projection."""
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def test(p,m,n):
    q=p**(m-1)
    t=p**n
    N=n-m+1
    def level(a):
        j=0
        while j<n and a%p==0:
            j+=1
            a//=p
        return j
    rows=[]
    for i in range(q):
        v=[0]*(n+1)
        for k in range(i,t,q):
            v[level(k)]+=1
        rows.append(v)
    mat=smith_normal_form(Matrix(rows),domain=ZZ)
    diag=[abs(mat[j,j]) for j in range(min(mat.shape)) if mat[j,j]]
    assert diag==[1]+[p**N]*(m-1)
    def b(a):
        v=[0]*t
        for i in range(q):
            v[i]+=1
            v[(a*i)%t]-=1
        return v
    def translated(a,v):
        w=[0]*t
        for i,c in enumerate(v):
            w[(i*a)%t]=c
        return w
    # Use the finite character x -> x^phi(t)-1 mod t^2/p.
    # Products of two such differences are zero modulo t^2.
    modulus=t*t//p
    phi=t-t//p
    phi_q=q-q//p
    units=[a for a in range(1,t) if gcd(a,p)==1]
    log={a:pow(a,phi,modulus)-1 for a in units}
    for a in units[:10]:
        v=b(a)
        assert all(sum(v[i::q])==0 for i in range(q))
        assert (sum(v[i]*log[i] for i in units)+phi_q*log[a])%modulus==0
        for c in units[-3:]:
            assert b(a*c)==[x+y for x,y in zip(v,translated(a,b(c)))]


if __name__=='__main__':
    count=0
    for p,d in ((2,8),(3,5),(5,4),(7,3)):
        for n in range(2,d+1):
            for m in range(2,n+1):
                test(p,m,n)
                count+=1
    print(count,'coinvariant and cocycle systems passed')
