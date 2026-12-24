from flint import arb,ctx
from math import comb


def u(m,n):
    y=comb(2*m,m)
    s=arb(0)
    for j in range(1,m+1):
        y=-y*(m-j+1)//(m+j)
        s+=y*arb(n*n-j*j).log()
    s+=comb(2*m,m)*arb(n).log()
    return (-1)**(m+1)*s


if __name__=='__main__':
    ctx.prec=2200
    diag=[None]
    near=[None]
    for m in range(1,385):
        diag.append(u(m,2*m))
        near.append(u(m,m+1))
        assert diag[m]>0 and near[m]>0
        if m in [24,48,96,192,384]:
            a=sum(u(k,2*m)/diag[k] for k in range(1,m))
            b=sum(u(k,m+1)/near[k] for k in range(1,m))
            c=diag[m]*(arb(27)/4)**m*arb(m).sqrt()*arb(3).log()/(4*arb.pi()/3).sqrt()
            assert 0<a<arb(1)/4 and 0<b<arb(1)/4
            print(m,float(a),float(b),float(c),flush=True)
