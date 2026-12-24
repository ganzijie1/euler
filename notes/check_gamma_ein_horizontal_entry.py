from flint import arb, arb_mat, ctx
from math import comb

def matrix(n):
    b=arb_mat(n,n)
    h=sum(arb(1)/i for i in range(1,n+1))
    for i in range(n):
        if i:
            h+=arb(1)/(n+i)
        b[i,i]=h
        for j in range(i):
            b[j,i]=arb((-1)**(i-j))/(i-j)
            b[i,j]=-b[j,i]*comb(n+j,j)/comb(n+i,i)
    return b

if __name__=="__main__":
    for n in [4,8,16,32,64,96]:
        ctx.prec=3*n+120
        e=arb.const_euler().exp()
        err=matrix(n).exp()[0,0]/(n*e)-1
        assert not err.contains(0)
        print(n,err.str(7),(err*comb(2*n,n)).str(10),flush=True)
