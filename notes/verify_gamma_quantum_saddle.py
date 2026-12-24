import mpmath as mp
mp.mp.dps=65

def center(p,n):
    j=n//p
    r=mp.root(mp.mpf(n)/p,p)
    first=n%p
    w=mp.mpf(1)
    s=w
    z=mp.harmonic(first)-mp.harmonic(j)/p
    t=z
    for m in range(first+p,n+1,p):
        k=m-p
        w *= (j/mp.rf(k+1,p))**2
        t += sum(1/mp.mpf(k+i) for i in range(1,p+1))+1/mp.mpf(p*j)
        s += w
        z += t*w
        j -= 1
        if w < s*mp.mpf('1e-60') and m>3*r: break
    return z*p/(s*(p-1))-mp.euler

for p in [3,5,7]:
    for a in [10,30,75]:
        n=p*a**p+1
        al=mp.pi/p
        r=mp.root(mp.mpf(n)/p,p)
        phase=2*r*mp.sin(al)-2*n*al-al/2
        t=mp.exp(-2*(1-mp.cos(al))*r)*2*mp.pi/(p-1)
        v=center(p,n)
        b=(p*center(p,n*p)-v)/(p-1)
        print(p,a,*[mp.nstr(z,6) for z in [mp.sin(phase),-v/t,(p-1)*b/t]])

