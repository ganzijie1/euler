from flint import fmpz_mat
from sympy import primerange
from math import comb,gcd,prod
def reverse(n):
    primes=list(primerange(2,n+1))
    k=len(primes)
    U=[]
    for p in primes:
        v=[0]*n
        h=p
        while h<=n:
            for a in range(h,n+1,h):v[a-1]+=1
            h*=p
        u=[]
        while v:
            u.append(v[0])
            v=[b-a for a,b in zip(v,v[1:])]
        U.append(u)
    W=fmpz_mat(U).transpose().tolist()
    H=fmpz_mat(W[n-k:]).hnf()
    d=abs(int(H.det()))
    assert d
    out=[0]*n
    for r in range(n-k-1,0,-1):
        H=fmpz_mat(H.tolist()+[W[r]]).hnf()
        H=fmpz_mat(H.tolist()[:k])
        z=prod(int(H[i,i]) for i in range(k))
        assert z and d%z==0
        out[r]=d//z
        d=z
    assert d==1
    return out
def run(n):
    from verify_gamma_cm_gregoryterminal import data
    b=data(n)[2]
    G=reverse(n)
    a=[(i,gcd(v,b[i])) for i,v in enumerate(G) if v and gcd(v,b[i])>1]
    blocked=[(i,v.bit_length()-1-2*(n-2-i)) for i,v in enumerate(G) if v>4**(n-2-i)]
    print(n,len(a),prod(v for i,v in a).bit_length(),a if n<160 else a[:10],blocked,flush=True)
if __name__=='__main__':
    for n in (43,101,149,251,503):run(n)
