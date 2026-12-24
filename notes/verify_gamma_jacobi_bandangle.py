"""Validate the rational two-dimensional normalization and the degree change."""
from verify_gamma_jacobi_bandminimum import system,reduce,ctx,arb,fmpq,fmpz_mat,comb


def check_raise(n,k):
    def poly(n,k,j):
        return (-1)**j*comb(n,j)*comb(n+k-j,n)
    for j in range(k+2):
        old = 0 if not j else poly(n,k,j-1)
        assert (n+1)*old==(n+k+2)*poly(n+1,k,j)-(k+1)*poly(n+1,k+1,j)
    cost = fmpq(n+k+2,(n+1)*k*comb(n+1,k))+fmpq(1,(n+1)*comb(n+1,k+1))
    assert cost==fmpq(n+2,(n+1)*k*comb(n,k))


def check(n):
    M,T=system(n,1)
    scale=2**(n//24)
    F=fmpz_mat([[x*(scale if i+1<=n//16 else 1) for x in row]
                for i,row in enumerate(M.tolist())])
    X=F*(F.transpose()*F).solve(T*scale)
    assert F.transpose()*X==T*scale
    G=X.transpose()*X
    alpha=-G[0,1]/G[1,1]
    rho2=G.det()/G[1,1]**2
    pair=reduce(G)
    for (s,a),val in pair:
        assert val/G[1,1]==(a-s*alpha)**2+rho2*s*s
        assert abs(s*arb.const_euler()-a)*(n+1)<arb(val).sqrt()
    rho=arb(rho2).sqrt()
    tilt=(arb(alpha)-arb.const_euler())/rho
    print(n,float(rho.log()/n),float(tilt),float(arb(pair[1][1]/G[1,1]).sqrt()))


if __name__=="__main__":
    ctx.prec=1024
    for n in range(1,41):
        for k in range(1,n+1):
            check_raise(n,k)
    print("degree checks",820)
    for n in (24,48,96,144,192,256):
        check(n)
