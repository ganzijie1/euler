from math import comb,log
from flint import fmpz_mat,fmpq_mat
from sympy import primerange


def gram(d):
    n=2*d
    C=[[comb(i,j) for i in range(1,n+1)] for j in range(d)]
    for p in primerange(2,n+1):
        row=[0]*n
        m=p
        while m<=n:
            for j in range(m-1,n,m):
                row[j]+=1
            m*=p
        C.append(row)
    A=fmpz_mat(C)
    B=fmpq_mat(A*A.transpose())
    e=fmpq_mat([[1]]+[[0]]*(len(C)-1))
    u=B.solve(e)
    w=fmpq_mat(A.transpose())*u
    assert fmpq_mat(A)*w==e
    return w,u[0,0]


if __name__=='__main__':
    for d in (8,12,16,20,24,32,40,50,60,70,80,100,120,160,200):
        w,m=gram(d)
        r=comb(3*d,d)/comb(2*d,d)-1
        print(d,round((log(int(m.p))-log(int(m.q)))/(2*d),6),round(log(r)/(2*d),6),flush=True)
