from math import factorial as f, comb
from fractions import Fraction as F

def check(d,k):
    W=[(-1)**(k-j)*F(comb(k,j)*j**k,f(k)) for j in range(k+1)]
    a=[0]*(d*k+1)
    for j in range(1,k+1):
        p=F(1)
        for m in range(1,d*j+1):
            a[m]+=p*F(m,d*j)*W[j]
            p*=1-F(m,d*j)
    assert not any(a[:k])
    assert min(a[k:])>0 and sum(a)==1 and a[k]==F(1,d**k)
    for j in range(1,d*k+1):
        out=sum(a[m]*F((-1)**(m-j)*comb(m,j)*j**m,f(m)) for m in range(j,d*k+1))
        assert out==(W[j//d] if j%d==0 else 0)

if __name__=='__main__':
    for d in range(2,8):
        for k in range(1,17):
            check(d,k)
    print('Checked 96 dilation rows')
