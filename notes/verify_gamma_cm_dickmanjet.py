from fractions import Fraction as Q
from math import factorial
count=0
for p in (5,7,11,13,17,19):
    a=[Q(0),Q(1)]+[Q(i**2+3,i) for i in range(2,p)]
    for n in range(p,125):
        q,d=divmod(n,p)
        T=p**q*factorial(p*q)
        x=Q(0) if d==0 else d**q*(1+p*q+Q(3*p*q*(q-1),4*d))*a[d]
        a.append((x+p*p*(n+1))/T)
    for w in (1,-2,5):
        e=[Q(1)]
        for n in range(1,len(a)):
            e.append(w*sum(i*a[i]*e[n-i] for i in range(1,n+1))/n)
        f=[n*a[n]-sum(a[j]*e[n-j] for j in range(n+1)) for n in range(len(a))]
        assert f[2]
        for n in range(p,len(a)):
            q,d=divmod(n,p)
            T=p**q*factorial(p*q)
            u=d**q*(1+p*q)+Q(3*p*q*(q-1),4)*d**(q-1)
            v=p*q*d**(q-1)
            diff=T*e[n]-(u+w*v)*e[d]
            assert diff.numerator%(p*p)==0 and diff.denominator%p
            if w==1:
                diff=T*f[n]-(u+v)*f[d]
                assert diff.numerator%(p*p)==0 and diff.denominator%p
            count+=1
print('second digit exponential tests',count)
