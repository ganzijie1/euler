"""Direct integer checks modulo cyclotomic polynomials."""
from collections import Counter
from fractions import Fraction as F

def A_mod(p,q):
    series=sum((F((-p)**j,j+1) for j in range(3*qbits+6)),F(0))
    return series.denominator*pow(series.numerator,-1,q)%q

count=0
for p in (3,5,7):
    for qbits in (4,5,6):
        q=p**qbits
        t=q//p
        A=A_mod(p,q)
        # Compute the group logarithm by complete enumeration.
        roots=[pow(a,t,q) for a in range(1,p)]
        assert all(pow(z,p-1,q)==1 for z in roots)
        logs={}
        a=1
        for j in range(t):
            for w in roots:
                logs[a*w%q]=j
            a=a*(1+p)%q
        assert len(logs)==(p-1)*t
        for r in (1,2,1+p,p-1,2*p+1):
            z=-r*A%q
            phi=(z+r*p*logs[z])%q
            co=Counter((x+r*p*e)%q for x,e in logs.items())
            if qbits%2:
                for b in range(p):
                    co[(phi+t*b*b*pow(2*z,-1,p))%q]-=p**(qbits//2)
            else:
                co[phi]-=p**(qbits//2)
            assert all(co[x]==co[(x+t)%q] for x in range(q))
            count+=1
print(count,'exact cyclotomic checks passed')
