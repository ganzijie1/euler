from flint import nmod_mat

def values(count,p):
    inv=[0]+[pow(k,-1,p) for k in range(1,2*count+1)]
    H=[0]
    for i in inv[1:]:
        H.append((H[-1]+i)%p)
    F=[0]
    G=[0]
    w=1
    for k in range(count):
        F.append((F[-1]+w)%p)
        G.append((G[-1]+w*H[k])%p)
        w=w*inv[k+1]**2%p
    D=[]
    for n in range(count):
        a,u,v,w=1,0,0,1
        phi=1
        for k in range(1,n+1):
            phi=phi*(n+1-k)*(n+k)*inv[k]%p
            q=phi**2%p
            t=2*q*((H[k]-H[n+k]-H[n-k])*F[k]+G[k])%p
            a+=q*F[k]-k*t
            u+=t
            v-=k*q
            w+=q
        D.append((a*w-u*v)%p)
    return D

def search(D,p,r,d):
    m=(r+1)*(d+1)
    assert len(D)>m+r
    rows=[]
    for n in range(m+1):
        a=D[n:n+r+1]
        b=a[:]
        for _ in range(d):
            a=[v*n%p for v in a]
            b.extend(a)
        rows.append(b)
    return m-nmod_mat(rows,p).rank()

if __name__=='__main__':
    prime=1000003
    data=values(1000,prime)
    from check_gamma_bessel_period import pair
    assert all(data[i]==pair(i)[0]%prime for i in range(45))
    for r,d in [(6,35),(10,40),(14,42),(20,35),(30,28),(40,20),(55,15)]:
        print(r,d,search(data,prime,r,d),flush=True)
