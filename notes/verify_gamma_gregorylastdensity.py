from verify_gamma_cm_gregoryterminal import data,gcd
from sympy import primerange,factorint

checks=hits=tests=0
for p in primerange(11,401):
    T,D,b=data(p)
    for d in range(2,p-3):
        r=p-1-d
        A=b[r]//gcd(b[r],r)
        checks+=1
        for q in primerange(2,d+2):
            if q*(q-1)<=d or r%q==0: continue
            def score(i):
                v=0
                a=i
                while a%q==0:
                    v+=1
                    a//=q
                return i+(q-1)*v
            i=max(range(r+q-r%q,p,q), key=score)
            assert (A%q==0)==((i-r)%(q-1)==0),(p,d,q)
            tests+=1
            hits+=int(A%q==0)
print(checks,hits,tests)
