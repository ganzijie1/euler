from flint import arb,ctx


def test(N):
    ctx.prec=6*N+500
    n=2*N+1
    logs=[arb(j).log() for j in range(1,n+1)]
    vals=[(j & -j).bit_length()-1 for j in range(1,n+1)]
    H=arb(1)
    r=[]
    for j in range(2,N+2):
        H+=arb(1)/j
        r.append(arb.const_euler()+logs[j-1]-H+arb(1)/(2*j))
    d=vals[1:N+1]
    for k in range(1,N+1):
        logs=[2*y-x-z for x,y,z in zip(logs,logs[1:],logs[2:])]
        vals=[2*y-x-z for x,y,z in zip(vals,vals[1:],vals[2:])]
        c=r[k-1]/logs[0]
        dc=(d[k-1]-c*vals[0])/logs[0]
        if k==1:
            h=arb(1)/12-c
        if k in [16,32,64,128,256,512,1024]:
            l=arb(2*k).log()
            a=(-1)**(k+1)*c*k/(2*h*l)
            b=(-1)**k*dc*5/(16*h*4**k*l*l)
            print(k,float(a),float(b),flush=True)
            assert a>0 and b>0
        for j in range(k,N):
            r[j]-=c*logs[j-k+1]
            d[j]-=c*vals[j-k+1]+dc*logs[j-k+1]


if __name__=='__main__':
    test(512)
