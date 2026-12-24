from sympy import primerange

examples=[p for p in primerange(3,200000) if pow(2,p-1,p*p)==1]
assert examples==[1093,3511]
for p in examples:
    assert pow(2,p-1,p**3)!=1
    f=[(pow(n,p-1,p*p)-1)%(p*p) for n in range(3*p+1)]
    tests=0
    for a in range(1,3*p):
        for b in range(1,(3*p-1)//a+1):
            assert (f[a*b]-f[a]-f[b])%(p*p)==0
            tests+=1
    assert (f[3*p]-f[3]-f[p])%(p*p)!=0
    assert f[0]%p!=0
    print(p,tests,f[3],pow(2,p-1,p**3))
