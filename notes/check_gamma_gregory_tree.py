from sys import argv


def val(n):
    return (n & -n).bit_length()-1


def lift(p,h):
    while p and p[-1]==0:
        p.pop()
    if not p:
        raise ArithmeticError("full disk survives")
    v=min(val(a) for a in p if a)
    return [a>>v for a in p],h-v


def search(bits):
    m=4*bits
    target=m-bits
    prec=target+m-m.bit_count()
    mask=(1<<prec)-1
    p=[0]
    q=[1]
    for j in range(m):
        p=[(a-j*b+(c<<j)) & mask for a,b,c in zip([0]+p,p+[0],q+[0])]
        q=[(a-j*b) & mask for a,b in zip([0]+q,q+[0])]
    disks=[(0,*lift(p,prec))]
    for t in range(bits):
        new=[]
        for a,p,h in disks:
            mask=(1<<h)-1
            for r in (0,1):
                if (sum(p) if r else p[0])&1:
                    continue
                if r:
                    u=p.copy()
                    for k in range(len(p)-1,0,-1):
                        for i in range(k-1,len(p)-1):
                            u[i]=(u[i]+u[i+1]) & mask
                else:
                    u=p
                g=[(b<<j)&mask for j,b in enumerate(u[:h])]
                new.append((a+(r<<t),*lift(g,h)))
        disks=new
    large=[a for a,p,h in disks if a>3*target]
    scores=[]
    for n in large:
        z=0
        for j in range(m):
            v=val(n-j)
            z += (1<<(j+bits-v))*pow((n-j)>>v,-1,1<<m)
        z %= 1<<m
        assert z
        scores.append(val(z)-bits)
    print(bits,len(disks),len(large),max(scores,default=None))
    from flint import fmpq
    z=fmpq(0)
    out=[]
    for n in range(1,3*target+1):
        z=2*z+fmpq(1,n)
        v=val(int(z.p))-val(int(z.q))
        if 3*v>=n:
            out.append((n,v))
    print(out)


if __name__=='__main__':
    search(int(argv[1]))
