from flint import arb,ctx,fmpq,fmpz_poly
ctx.prec=320
g=arb.const_euler()
def greedy(N,verbose=False):
    x=fmpq(0)
    a=[0]
    row=[1]
    f=[fmpq(0)]
    for n in range(1,N+1):
        row=[0]+[i*((row[i] if i<n else 0)+row[i-1]) for i in range(1,n+1)]
        raw=fmpq(sum(x*y for x,y in zip(row,a)),row[-1])
        sign=(-1)**(n-1)
        whole=raw.floor()
        c=(sign*n*(g-arb(x))-arb(raw-whole)+arb('0.5')).floor().unique_fmpz()
        assert c is not None
        c-=whole
        a.append(int(c))
        f.append(raw+c)
        x+=sign*f[-1]/n
        assert abs(g-arb(x))*2*n<1
        if verbose and n in [8,16,32,64,128,256,512]:
            print(n,'scaled error',float(n*(g-arb(x))),'f',float(f[-1]),'bits',a[-1].bit_length())
    return a,f
if __name__=='__main__':
    a,f=greedy(512,True)
    t=fmpz_poly([0,1])
    D=1+t
    B=D+t**2
    C=D**2+D*t**2+t**4
    P=t*D-t**3
    F=fmpz_poly(a)
    for U,V,k,r in [(P,D,18,-1),(P*D**6*B-t**18,D**7*B,76,-1),
      ((P*D**6*B-t**18)*D**26*B*C-t**76,D**33*B**2*C,404,1)]:
        R=V*F-U
        assert not R.truncate(k) and R[k]==r
        assert U.gcd(V)==1
        print(U.degree(),V.degree(),k,r)
