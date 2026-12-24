from fractions import Fraction as F
from math import comb
from verify_gamma_harmoniclocalorbit import D


def vp(x,p):
    if not x:
        return 1000000
    n,d=x.numerator,x.denominator
    t=0
    while n%p==0:
        t+=1
        n//=p
    while d%p==0:
        t-=1
        d//=p
    return t


def U(j,d):
    terms={}
    for i in range(d+1):
        y=j+i
        c=(-1)**i*comb(d,i)*D(y)
        for b,u in [(y,c),(y+1,-c),(2*y,-c),(2*y+2,c)]:
            terms[b]=terms.get(b,0)+u
    return terms


def detval(matrix,q):
    val=0
    for i,row in enumerate(matrix):
        p=min(range(i,len(matrix)),key=lambda j:vp(matrix[j][i],q))
        matrix[i],matrix[p]=matrix[p],matrix[i]
        v=matrix[i][i]
        assert v
        val+=vp(v,q)
        for j in range(i+1,len(matrix)):
            c=matrix[j][i]/v
            for h in range(i+1,len(matrix)):
                matrix[j][h]-=c*matrix[i][h]
    return val


def test(q,A,L,m):
    d=L+4
    idx=[(a,l) for a in range(A+1) for l in range(1,L+1)]
    cols=[]
    diag=[]
    for a,b in idx:
        xi=-d-1-a if a else 0
        t=q*b+1
        terms=U(xi+q**m*t,d)
        cols.append([sum(F(c*q**(m*l),(i+h)**l) for i,c in terms.items()) for h,l in idx])
        diag.append([F(0) if a!=h else F((-1)**(d+1)*D(-1-a),t**l) if a else D(0)*(1-F(1,2**l))/t**l for h,l in idx])
    assert detval(cols,q)==detval(diag,q)


if __name__=='__main__':
    for p in [2,3,5,7]:
        for A,L in [(0,1),(1,2),(2,2)]:
            test(p,A,L,30)
        print(p,'ok',flush=True)
