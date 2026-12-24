"""Separate the planar minimum from the cost of an integral lift."""
from math import sqrt
from flint import fmpz_mat, fmpq_mat, fmpq
from notes.gamma_sondow_congruence import congruence


def gauss(a,b,c):
    assert a>0 and a*c>b*b
    while True:
        if c<a:
            a,c = c,a
        if 2*abs(b)<=a:
            return a,b,c
        t = int((2*b+a)//(2*a))
        b,c = b-t*a,c-2*t*b+t*t*a


def split(n):
    W,P,d,M,_ = congruence(n,3*n)
    H,T = P.hnf(transform=True)
    assert H[1,1] and T*P==H and abs(T.det())==1
    assert all(x%M==0 for row in H.tolist() for x in row)
    Y = T*W
    X = fmpz_mat(Y.tolist()[:2])
    Z = fmpz_mat(Y.tolist()[2:]).lll()
    B = X*Z.transpose()
    D = Z*Z.transpose()
    Q = fmpq_mat(X*X.transpose())-fmpq_mat(B)*D.inv()*fmpq_mat(B.transpose())
    N,den = Q.numer_denom()
    a,b,c = gauss(int(N[0,0]),int(N[0,1]),int(N[1,1]))
    assert a*c-b*b==N.det()
    scale = (d*M)**2
    radius2 = fmpq(sum(D[i,i] for i in range(D.nrows())),4*scale)
    second2 = fmpq(c,den*scale)
    def root(x):
        return sqrt(int(x.p)/int(x.q))
    print(n,int(H[0,0]*H[1,1])//M**2,root(fmpq(a,den*scale)),
          root(second2),root(radius2),root((3*n+1)*(second2+radius2)),flush=True)
    return second2,radius2


if __name__ == '__main__':
    for n,limit,power in ((12,302,12),(16,157,15),(20,190,19),(24,880,23),(28,122,26)):
        second2,radius2 = split(n)
        assert radius2*10**16 < second2
        assert (3*n+1)*second2 < fmpq(limit,10**power)**2
