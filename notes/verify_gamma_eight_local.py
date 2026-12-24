def coefficients(h,m,delta=0):
    q=7**h
    D=7**m
    H=H2=0
    C=[0]
    def r(n,j):
        a=0
        while n%7==0:
            n//=7
            a+=1
        return pow(7,2*h-j*a,D)*pow(n,-j,D)%D
    for n in range(1,2*q):
        u,v=r(n,1),r(n,2)
        H=(H+u)%D
        extra=delta*v*36*pow((n*n+1)*(n*n+4)*(n*n+9),-1,D) if delta else 0
        C.append((H-u*pow(2,-1,D)-(97*n+35*n**3)*(H2+u+v*pow(2,-1,D))*pow(288,-1,D)+v*pow(32,-1,D)-35*q*q*pow(1728,-1,D)+extra)%D)
        H2=(H2+v)%D
    return C

def local(h,m,weights=False,delta=0):
    from flint import nmod_poly
    D=7**m
    q=7**h
    d=q-1
    C=coefficients(h,m,delta)
    H=nmod_poly(C[2:2*q-1],D)
    def multiply(v):
        return nmod_poly((H*v).coeffs()[d-1:2*d-1],D)
    one=nmod_poly([1]*d,D)
    # mod 7, inverse of the triangular series is 32(1-z)^2/(1+z)^2
    U=nmod_poly([32]+[128*i*(-1)**i for i in range(1,d)],D)
    v=nmod_poly([],D)
    for _ in range(m):
        v+= (U*(one-multiply(v))).truncate(d)
    assert multiply(v)==one
    total=sum(map(int,v.coeffs()))%D
    if weights:
        norm=pow(total,-1,D)
        u=nmod_poly([0]+[int(v[d-1-i])*norm%D for i in range(d)],D)
        return [int(x) for x in (u*u).coeffs()]
    return total


if __name__=='__main__':
    for h in range(1,7):
        a=local(h,12)
        assert a%7==4
        print(h,a,[(a//7**i)%7 for i in range(12)],flush=True)
