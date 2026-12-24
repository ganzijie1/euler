from flint import fmpq as Q, fmpq_mat, arb,arb_mat,ctx
from math import factorial as f,log
def matrix(n,d,e):
    H=[Q(0)]
    for i in range(1,n+1):
        H.append(H[-1]+Q(1,i))
    def C(i,j,h):
        if (i-j)%h:
            return Q(0)
        b=i//h
        a=j//h
        return -H[a+1] if i==j else Q((-1)**abs(b-a)*f(a+1),f(b+1)*(b-a))
    return fmpq_mat([[e*C(i,j,d)-d*C(i,j,e) for j in range(n)] for i in range(n)])
def check(n,d,e):
    ctx.prec=50*n+500
    C=matrix(n,d,e)
    g=arb.const_euler()*(e-d)
    I=arb_mat([[arb(C[i,j])+(g if i==j else 0) for j in range(n)] for i in range(n)]).det()
    den=int(C.det().q)
    print(d,e,n,round(float(abs(I).log()),3),round(log(den),2),round(float(abs(I).log())/(n*n*log(n)),5),round(log(den)/(n*n*log(n)),5))
if __name__=='__main__':
    for d,e in [(1,2),(2,3),(3,4)]:
        for n in (8,16,24,32,48,64,96):
            check(n,d,e)
