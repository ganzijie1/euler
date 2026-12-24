from flint import nmod_poly
from sympy import primerange


def lift(p):
    n=(p-1)//2
    inv=[0,1]
    for j in range(2,p):
        inv.append(-(p//j)*inv[p%j]%p)
    q=nmod_poly(inv[1::2],p).inverse_series_trunc(n+1)
    u=q*q
    prev,cur=0,inv[2]
    for j in range(1,n):
        term=(j==1)-int(q[j])+(2*(2*j-1)**2+16)*cur-(2*j-3)*(2*j-2)*prev
        prev,cur=cur,term*inv[2*j]*inv[2*j+1]%p
    v=[(int(q[n])-24*cur+12*prev-1)%p]
    for l in range(n-1):
        val=int(u[l+1])+(l==1)+(24 if l==0 else 48)
        val+=(8*l*l+16)*v[l]
        if l:
            val-=(2*l-2)*(2*l-1)*v[l-1]
        v.append(val*inv[2*l+1]*inv[2*l+2]%p)
    f=nmod_poly([1,-6,1],p*p)
    den=nmod_poly([1,1],p*p)
    main=int((f*den).inverse_series_trunc(n)[n-1])
    vneg=nmod_poly([x*(-1)**i for i,x in enumerate(v)],p)
    g=nmod_poly([1,-6,1],p)
    corr=int(((g*g).inverse_series_trunc(n)*nmod_poly([1,1],p)*vneg)[n-1])
    return (-1)**n*(main+p*corr)%(p*p)


if __name__=='__main__':
    from verify_gamma_bt_binetprime import corner,moments
    c=moments(130)
    for p in primerange(5,130):
        assert lift(p)==corner(c,p),p
    extra=[]
    for p in primerange(5,10001):
        if p%4==1 and lift(p)==0:
            extra.append(p)
    print('p^4 or more',extra)
