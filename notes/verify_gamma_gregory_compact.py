from flint import fmpq as Q, fmpz_mat as Mat
from math import comb, lcm
from sympy import divisors, isprime


def test(start,n):
    h=[Q(1)]
    for i in range(1,n+1):
        h.append(-sum(h[j]/(i-j+1) for j in range(i)))
    y=[]
    for j in range(start,n):
        m=j//2
        y.append(-sum((-1)**k*comb(j-m,k)*h[m+k+1]/(m+k+1) for k in range(j-m+1)))
    d=len(y)
    den=lcm(*(int(a.q) for a in y))
    row=[int(a*den)*2**(j+start) for j,a in enumerate(y)]
    g=Mat([row]+[[int(i==j)*den*2**(j+start) for j in range(d)] for i in range(d)])
    b=Mat(g.hnf().tolist()[:d]).lll()
    assert abs(b[0,0])==row[0]
    assert den==lcm(*(int((h[i]/i).q) for i in range(1,n+1)))
    assert abs(b.det())==den**(d-1)*2**sum(range(start,n))
    assert all(b[0,j]*row[0]==b[0,0]*row[j] for j in range(d))
    a=b*b.transpose()
    last=1
    lower=None
    for k in range(d):
        diag=a[k,k]
        assert diag>0
        if k:
            bound=Q(4*diag,last*den**2*d)
            lower=min(lower,bound) if lower else bound
        for i in range(k+1,d):
            for j in range(k+1,i+1):
                a[i,j]=(diag*a[i,j]-a[i,k]*a[j,k])//last
        last=diag
    print(start,n,lower.p.bit_length()-lower.q.bit_length()-1,
          Q(row[0],b[0,0]),lcm(*(int((h[i]/i).q) for i in range(1,n+1)))//den,flush=True)


if __name__=='__main__':
    for i in range(91,1025):
        factor=i
        for k in divisors(i):
            if isprime(k+1):
                factor*=k+1
        assert factor < 2**(i-45-(i-91)//2)
    for s in [10,20,40]:
        test(s,2*s+10)
