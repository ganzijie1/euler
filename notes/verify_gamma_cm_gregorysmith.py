from flint import fmpz_mat
from math import lcm
from sympy import primerange
def expected(m):
    q=1
    for p in primerange(2,m+1):
        j=1
        while p**j<=m:
            t=j*p**j-(j-1)*p**(j-1)
            if m>=t:
                q*=p**(m+1-t)
            j+=1
    return q
def test(m):
    d=lcm(*range(1,m+1))
    B=fmpz_mat([[d//(j-i+1) if i<=j else 0 for j in range(m)] for i in range(m)]
            +[[d*int(i==j) for j in range(m)] for i in range(m)])
    H=B.hnf()
    size=d**m
    for i in range(m):
        size//=int(H[i,i])
    assert size==expected(m),(m,size,expected(m))
    return size
if __name__=='__main__':
    prev=1
    for m in range(1,81):
        z=test(m)
        if m in [2,3,5,6,14,15,16,17,20,21,45,80]:
            print(m,z//prev)
        prev=z
