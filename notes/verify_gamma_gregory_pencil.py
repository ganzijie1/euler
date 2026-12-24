from flint import fmpq as Q, fmpq_mat as M
from sympy import primerange


def residue(x,p):
    if not x:
        return None
    a,b=int(x.p),int(x.q)
    d=0
    while a%p==0:
        d+=1
        a//=p
    while b%p==0:
        d-=1
        b//=p
    return d,a*pow(b,-1,p)%p


def coefficients(n):
    h=[Q(1)]
    for i in range(1,2*n):
        h.append(-sum(h[j]/(i-j+1) for j in range(i)))
    v=[-h[i]/i for i in range(1,2*n)]
    s=[sum(v[:i],Q(0)) for i in range(n)]
    a=M([[v[i+j] for j in range(n)] for i in range(n)])
    b=M([[-x,Q(1,n)] for x in s])
    t=b.transpose()*a.solve(b)
    return [1-t[0,0],-2*t[0,1],-t[1,1]]


def test(p,n):
    coeff=coefficients(n)
    values=[residue(x,p) for x in coeff]
    disc=coeff[1]**2-4*coeff[0]*coeff[2]
    assert values==[(0,1),(0,2),(0,(p-1)//2)]
    assert residue(disc,p)==(0,6%p)
    assert disc>0 and coeff[2]<0
    print(p,n,values,residue(disc,p),flush=True)


if __name__=='__main__':
    for p in primerange(5,44):
        test(p,p)
    test(5,25)
    test(7,49)
