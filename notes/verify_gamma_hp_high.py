from fractions import Fraction as F
from math import factorial, comb
def residue(x,q):
    return x.numerator*pow(x.denominator,-1,q)%q
def values(p,M,K):
    q=p**(M+1)
    H=[0]
    for j in range(1,4*M*p+1):
        H.append((H[-1]+residue(F(p,j),q))%q)
    for n in range(0,4*M*p+1,p):
        X=[0,0]
        Y=[0,0]
        w=binom=1
        for j in range(n+1):
            for i,a in enumerate((3,4)):
                v=w*pow(binom,a,q)%q
                X[i]+=v
                Y[i]+=v*(a*(H[n]-H[n-j])+(a-1)*H[j])
            w=w*(j+1)*K%q
            binom=binom*(n-j)//(j+1)
        r=(4*Y[0]*pow(X[0],-1,q)-3*Y[1]*pow(X[1],-1,q))%q
        assert r%p==0
        yield r//p
M=7
c=[F(0)]
for m in range(1,M+1):
    c.append(sum((-1)**(j+1)*c[m-j]/factorial(j)**3 for j in range(1,m))
             +(-1)**(m+1)*sum(F(1,j) for j in range(1,m+1))/factorial(m)**3)
    assert c[m]>c[m-1]/2
count=0
for p in (31,37,41,43):
    for K in (1,2,3,4,5,7,11):
        V=list(values(p,M,K))
        for m in range(1,M+1):
            D=sum((-1)**j*comb(4*m,j)*V[j] for j in range(4*m+1))
            assert (D-p**(m-1)*residue(9*factorial(4*m)*c[m]*K**m,p))%p**m==0
            count+=1
print(count,'congruences verified')
