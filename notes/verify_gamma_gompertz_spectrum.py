from flint import ctx, arb, arb_mat
from math import factorial


def check(n):
    ctx.prec = (n.bit_length()+10)*n+180
    g = arb(1).exp()*(-arb(-1).ei())
    q,p = [1,2],[0,1]
    for j in range(1,2*n):
        for v in (q,p):
            v.append(2*(j+1)*v[-1]-j*j*v[-2])
    def det(v):
        old = [arb(1)]*(len(v)+2)
        row = list(map(arb,v))
        for j in range(2,n+1):
            old,row = row,[(row[i]*row[i+2]-row[i+1]**2)/old[i+2] for i in range(len(row)-2)]
        if n<=32:
            assert row[0].overlaps(arb_mat([[v[i+j] for i in range(n)] for j in range(n)]).det())
        return row[0]
    f = arb(1)
    for j in range(n):
        f *= factorial(j)**2
    b = det(q)
    a = det([g*x-y for x,y in zip(q,p)])
    assert a>0 and b>0
    scale = arb(n)*arb(n).sqrt()
    print(n,*[v.str(10) for v in ((b/a).log()/scale,(b/f).log()/scale,(f/a).log()/scale)],flush=True)


if __name__=="__main__":
    for n in (8,16,32,64,128,256):
        check(n)
