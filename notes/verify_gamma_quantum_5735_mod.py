from verify_gamma_quantum_5735 import compute as exact


def compute(p,h):
    n=p**h
    prec=3*h+7
    M=p**(prec+h)
    def strip(x):
        v=0
        while x%p==0:
            v+=1
            x//=p
        return v,x
    f=[1]
    v=[0]
    harm=[0]
    for i in range(1,n+1):
        d,b=strip(i)
        f.append(f[-1]*b%M)
        v.append(v[-1]+d)
        harm.append((harm[-1]+p**(h-d)*pow(b,-1,M))%M)
    inv=[pow(x,-1,M) for x in f]
    u=14 if p==5 else 5*pow(2,-1,M)
    q=35//p
    z=pow(u,-1,M)
    w=u**2 if p==5 else pow(u,-2,M)
    A=B=0
    for l in range(n//35+1):
        for k in range((n-35*l)//q+1):
            m=n-35*l-q*k
            loss=v[n]-v[m]-v[k]-v[l]+k+(-2 if p==5 else 2)*l
            if 2*loss>=prec+h:
                break
            common=(p**loss*f[n]*inv[k]*inv[l]*pow(z,k,M)*pow(w,l,M))**2%M
            for j in range(m//p+1):
                i=m-p*j
                b=common*(inv[i]*inv[j]*pow(u,j,M)*p**(v[m]-v[i]-v[j]-j))**2%M
                B=(B+b)%M
                A=(A+b*(35*harm[i]-q*harm[j]-p*harm[k]+harm[l]))%M
    assert A%n==0 and B%p==2
    return A//n*pow(24*B,-1,p**prec)%p**prec


if __name__=='__main__':
    A,B=exact(343)
    for p in [5,7]:
        prev=None
        for h in range(1,6):
            value=compute(p,h)
            if h<=3:
                r=A[p**h]/(24*B[p**h])
                modulus=p**(3*h+7)
                assert value==r.numerator*pow(r.denominator,-1,modulus)%modulus
            if prev is not None:
                d=value-prev
                v=0
                assert d
                while d%p==0:
                    d//=p
                    v+=1
                print(p,h-1,v,d%p)
                assert v=={5:[5,9,13,16],7:[3,8,11,14]}[p][h-2]
            prev=value
