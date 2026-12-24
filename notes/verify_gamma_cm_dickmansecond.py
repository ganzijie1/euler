from verify_gamma_cm_dickmaninverse import a,primes,factorial,Q
count=0
for p in primes[1:]:
    for n in range(p+1,len(a)):
        q,d=divmod(n,p)
        if not d:
            continue
        t=p**q*factorial(p*q)*a[n]-d**q*(1+p*q+Q(3*p*q*(q-1),4*d))*a[d]
        assert t.numerator%(p*p)==0 and t.denominator%p,(p,n,t)
        count+=1
print('second digit cases',count)
