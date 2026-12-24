from flint import fmpq as Q, nmod_mat


def coefficients(count,c,r):
    b=[Q(1)]
    d=[Q(1)]
    a=[Q(0)]
    term=[Q(1)]
    s=-r
    for j in range(1,count+1):
        term.append(term[-1]*(j-c)/(j+1))
        b.append(-sum(b[j-i]/(i+1) for i in range(1,j+1)))
        d.append(-sum(d[j-i]*term[i] for i in range(1,j+1)))
        a.append(((c-1)*s+d[j]-b[j])/j)
        s+=a[-1]
    return a


def test(p,k,c,r,digits):
    n=p**k
    u=p-1
    mod=p**(digits+k)
    v=coefficients(2*n-1,c,r)
    def reduce(x):
        return int(x.p)*pow(int(x.q),-1,mod)%mod
    z=[reduce(n*p**((i-1)//u)*v[i]) for i in range(1,2*n)]
    h=nmod_mat([[z[i+j]*p**((i+u-1)//u+j//u-(i+j)//u)%mod
                 for j in range(n)] for i in range(n)],mod)
    s=Q(0)
    left=[]
    right=[]
    for i in range(n):
        m=p**(i//u)
        row=[reduce(-n*m*s),m%mod]
        left.append(row)
        right.append([(x*(1 if i%u==0 else p))%mod for x in row])
        s+=v[i+1]
    a=nmod_mat(left,mod)
    b=nmod_mat(right,mod)
    sol=b-b
    scale=pow(z[n-1],-1,mod)
    for step in range(2*u*(digits+k)+2):
        w=b-h*sol
        if not any(w.entries()):
            break
        sol+=nmod_mat(list(reversed(w.tolist())),mod)*scale
    assert h*sol==b
    t=a.transpose()*sol
    nums=[n-int(t[0,0]),-int(t[0,1])-int(t[1,0]),-int(t[1,1])]
    assert all(x%n==0 for x in nums)
    return [x//n%(mod//n) for x in nums]


if __name__=='__main__':
    for k in range(1,4):
        for c in [Q(1),Q(1,2),Q(1,3),Q(1,4),Q(1,6)]:
            f=test(5,k,c,Q(0),5)
            x=(f[0]-1)*c
            value=int(x.p)*pow(int(x.q),-1,3125)%3125
            if c==1:
                base=value
                linear=f[1]
            assert (value-base)%5**k==0
            if c==Q(1,6):
                assert (f[1]-linear)%5**k==0
            if c==Q(1,3):
                assert f[2]%5**k==0
            print(k,c,f,value,flush=True)
    for p in [7,11,13]:
        for k in [1,2]:
            c=Q(2,p+1)
            f=test(p,k,c,Q(0),4)
            assert f[2]%p**k==0
            print(p,k,c,f,flush=True)
