from flint import arb, ctx, fmpq
from math import lcm, comb


def best_residue(a,b,h):
    """Minimum |q*a-p*b| for 1<=q<=h, using convergents."""
    u,v=b,a%b
    r,s=0,1
    while v:
        c,w=divmod(u,v)
        if r+c*s>h:
            break
        u,v=v,w
        r,s=s,r+c*s
    return v


def check(limit):
    ctx.prec=12*limit+256
    gamma=arb.const_euler()
    H=fmpq(0)
    last=0
    skipped=[]
    for m in range(3,limit+1):
        a=(19*m+9)//10
        for i in range(last+1,a+1):
            H+=fmpq(1,i)
        last=a
        L=2*lcm(*range(a,2*m+1))
        scale=1<<(8*m)
        x=(H-fmpq(1,2*a)-gamma)*L*scale
        y=int(x.floor().unique_fmpz())
        h=int((arb(59*m)/50).exp().ceil().unique_fmpz())
        res=best_residue(y,scale,h)
        k=m+1
        # beta_k * (2k)! / (2k * prod_{j=1}^k(a^2-j^2))
        bound=fmpq(1,4*k*k*(2*k+1)*comb(a+k,k)*comb(a-1,k))
        if res-h<=h*scale*L*bound:
            skipped.append(m)
        if m%500==0:
            print(m,len(skipped),flush=True)
    print('not excluded',skipped[:80],len(skipped))


if __name__=='__main__':
    for b in range(2,40):
        for a in range(b):
            for h in range(1,b+1):
                assert best_residue(a,b,h)==min(min(q*a%b,-q*a%b) for q in range(1,h+1))
    check(3000)
