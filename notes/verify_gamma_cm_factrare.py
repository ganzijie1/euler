"""Compare integer recurrences using certified floors."""
from flint import arb,ctx,fmpq
from math import comb
def run(N):
    ctx.prec=2*N+192
    xlist=[4,8,16,3,9,5,7,30,0]
    xs=[arb(fmpq(1,v)) if v else arb.const_euler() for v in xlist]
    a=1-arb(2).log()
    b=[x-a for x in xs]
    last=[None]*len(xs)
    count=[0]*len(xs)
    required=count.copy()
    allowed=count.copy()
    D=2
    for n in range(1,N+2):
        c=int((a*D).floor().unique_fmpz())+1
        A=[c+int((y*D).floor().unique_fmpz()) for y in b]
        for i,v in enumerate(xlist):
            if v:
                assert (A[i]*v==D)==(D%v==0)
            if n>1:
                fails=(n-1)*A[i]!=(4*n-2)*last[i]
                count[i]+=fails
                if not v and not fails:
                    print('Euler recurrence holds',n-1)
                if v:
                    required[i]+=int((D%v==0)!=(old%v==0))
                    allowed[i]+=int(bool(D%v or old%v))
                    assert required[i]<=count[i]<=allowed[i]
        if n-1 in (64,256,1024,4096):
            print(n-1,dict(zip(xlist,count)),flush=True)
        old=D
        D=(4*n+2)*D//n
        last=A
    assert count[0]==1
    for i,v in [(1,8),(2,16)]:
        assert count[i]>=comb(N.bit_length()-1,v.bit_length()-3)
if __name__=='__main__':
    run(4096)
