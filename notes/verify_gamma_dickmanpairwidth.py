from math import comb
import mpmath as mp

def run(n):
    mp.mp.dps=60+int(6*n*mp.log10(n))
    N=n**6
    D=N*N
    m=n//2
    sig=mp.mpf(n)**-3
    b=mp.log1p(mp.mpf(n)**-14)
    W=sig**n*mp.factorial(m)/(n+1)/n**2
    q=mp.floor(mp.euler/W**2)*W**2
    r=mp.harmonic(N-1)-q
    raw=[mp.rf(N,k)*mp.exp(-D*mp.log1p(r*k/D)) for k in range(n+1)]
    moments=[mp.fsum((-1)**(k-i)*comb(k,i)*raw[i] for i in range(k+1))/sig**k for k in range(n+1)]
    def y(j):
        return mp.expm1(j*b)/sig
    output=[]
    for side in [-1,1]:
        endpoint=side*n**12
        a=y(endpoint)
        d=[side*(a*moments[i]-moments[i+1]) for i in range(n)]
        G=mp.matrix([[d[i+j] for j in range(m)] for i in range(m)])
        H=mp.matrix([[d[i+j+1] for j in range(m)] for i in range(m)])
        T=mp.inverse(mp.cholesky(G))
        roots=mp.eigsy(T*H*T.T,eigvals_only=True)
        js=[endpoint]
        for x in roots:
            j=int(mp.floor(mp.log1p(sig*x)/b))
            js.extend([j,j+1])
        assert max(map(abs,js))<=n**12
        V=mp.matrix([[y(j)**i for j in js] for i in range(n+1)])
        weights=mp.lu_solve(V,mp.matrix(moments))
        assert min(weights)>0
        mean=b*mp.fdot(js,weights)
        output.append(float(side*(mean-(q-mp.euler))/W))
    ratio=float(moments[n]/mp.fac2(n-1))
    print(n,ratio,*output)
    assert min(output)>0
for n in (6,10,16,24,32):
    run(n)
