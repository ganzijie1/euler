from flint import fmpq as Q, fmpz_mat as Z, fmpq_mat as R
from sympy import factorint, primerange
from math import log, gcd, comb


def build(n,lo):
    assert n%2==0
    h=[Q(1)]
    for j in range(1,n+1):
        h.append(-sum(h[j-i]/(i+1) for i in range(1,j+1)))
    vals=[]
    for m in range(1,n+1):
        vals.append(-sum(h[k]/k for k in range(1,n+1)))
        h=[h[0]]+[h[k]-h[k-1] for k in range(1,n+1)]
    I=list(range(lo,n//2+1))
    fac=[factorint(m*(n+1-m)) for m in I]
    a=Z([[f.get(p,0) for p in primerange(2,n+1)] for f in fac])
    t,z=a.hnf(transform=True)
    ker=Z(z.tolist()[t.rank():])
    if ker.nrows()==0:
        return
    y=R([[vals[m-1]+vals[n-m]] for m in I])
    residues,den=(ker*y).transpose().numer_denom()
    d=ker.nrows()
    zz=Z(residues.tolist()+[[int(i==j)*den for j in range(d)] for i in range(d)]).hnf()
    basis=(Z(zz.tolist()[:d]).inv().transpose()*den)
    basis,scale=basis.numer_denom()
    assert scale==1
    w=(basis*ker).lll()
    assert not any((w*a).entries())
    s=w*y
    assert s.numer_denom()[1]==1
    return w,s


def weighted(w,s,n,lo):
    scale=comb(n-1,(n-1)//2)
    weights=[(scale+comb(n-1,j-1)-1)//comb(n-1,j-1) for j in range(lo,n//2+1)]
    aux=Z([[int(x)*y for x,y in zip(row,weights)] for row in w.tolist()])
    _,op=aux.lll(transform=True)
    return op*w,op*s


def trial(n):
    lo=(n+3)//4
    res=build(n,lo)
    if res is None:
        return
    w,s=weighted(*res,n,lo)
    masses=[2*sum(x) for x in w.tolist()]
    if not any(masses):
        print(n,w.nrows(),'zero mass',flush=True)
        return
    good=[]
    for i,row in enumerate(w.tolist()):
        if not masses[i]:
            continue
        err=sum(Q(abs(x),comb(n-1,m-1)) for m,x in enumerate(row,lo))
        good.append((log(int(err.p))-log(int(err.q)),i))
    good.sort()
    x=good[0][1]
    y=next((i for _,i in good if masses[x]*s[i,0]!=masses[i]*s[x,0]),None)
    print(n,w.nrows(),round(log(gcd(*masses))/n,3),
          [(round(e,3),i) for e,i in good if i==x or i==y],flush=True)


if __name__=='__main__':
    for n in [98,104,128,160,192,224,256,314]:
        trial(n)
