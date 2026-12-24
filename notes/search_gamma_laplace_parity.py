"""An integer Gram-matrix search with rational roundoff bounds."""
from flint import fmpz_mat
from math import comb, log2

def bases(N):
    # Integral of exp(-2t) times 1, log(t), log(t)^2.
    T=1<<((8*N-1).bit_length())
    scale=1<<(12*N)
    extra=1<<(8*T)
    F=scale*extra
    logt=2*(T.bit_length()-1)*sum(F//((2*i+1)*3**(2*i+1)) for i in range(6*N))
    # Work in x=t/T, using 16*T terms.
    u=F*T
    totals=[0,0,0]
    for i in range(1,16*T+1):
        totals[0]+=u//i
        totals[1]-=u//(i*i)
        totals[2]+=2*u//(i*i*i)
        u=(-2*T*u)//i
    a,b,c=totals
    return scale,[scale//2,(b+a*logt//F)//extra,(c+2*b*logt//F+a*logt**2//F**2)//extra]

def gram(N):
    S,I=bases(N)
    h=[0]
    rows=[I]
    for j in range(1,2*N+1):
        h.append(h[-1]+S//j)
        a,b,c=rows[-1]
        rows.append([a//2,(b+a//j)//2,(c+2*b//j)//2])
    def entry(i,j):
        n=N+1
        p,q=i%n,j%n
        a,b,c=rows[p+q]
        if i<n and j<n:
            x=a
        elif i>=n and j>=n:
            x=c-(h[p]+h[q])*b//S+h[p]*h[q]*a//(S*S)
        else:
            x=b-h[p if i>=n else q]*a//S
        return comb(p+q,p)*x
    return S,fmpz_mat([[entry(i,j) for j in range(2*N+2)] for i in range(2*N+2)])

def search(N):
    S,G=gram(N)
    ridge=S>>(2*N)
    for i in range(2*N+2):
        G[i,i]+=ridge
    reduced,U=G.lll(rep="gram",transform=True,gram="exact")
    assert reduced==U*G*U.transpose()
    candidates=[]
    for i,row in enumerate(U.tolist()):
        v=list(map(int,row))
        b=sum(v[N+1:])
        if b%2 and max(map(abs,v))<=2**N:
            candidates.append((int(reduced[i,i])-ridge*sum(x*x for x in v),sum(v[:N+1]),b,v))
    if candidates:
        d,a,b,v=min(candidates)
        assert d>0
        print(N,round(log2(S)-log2(d),3),a,b,max(map(abs,v)).bit_length(),flush=True)
        return v
    print(N,"height exceeded",flush=True)

if __name__=="__main__":
    for N in [6,10,14,18,22,26,30,34,38,42]:
        search(N)
