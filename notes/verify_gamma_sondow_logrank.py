from flint import nmod_mat
from verify_gamma_sondow_cubic import rows
from fractions import Fraction as F
from math import comb


def d(i):
    if i>0:
        return (1-F(1,2**i))/i
    return F(2**(-i)-1,-2*i) if i else F(0)


def e(i):
    return sum(comb(4,j)*2**(4-j)*(-3)**j*d(i-j) for j in range(5))


def test(n,p=1000000007):
    u=rows(n,0)[0][n:]
    W=[]
    for t in range(3):
        diff=[0]*(2*n+t+1)
        for i,x in enumerate(u):
            for j,y in enumerate(u):
                k=j+t
                if k!=i:
                    v=x*y*pow(k-i,-1,p)%p
                    diff[i]=(diff[i]-v)%p
                    diff[k]=(diff[k]+v)%p
        assert sum(diff)%p==0
        w=[]
        a=0
        for v in diff[:-1]:
            a=(a+v)%p
            w.append(a)
        W.append(w)
    mat=nmod_mat([[0]*i+W[t]+[0]*(n-t-i) for t in range(3) for i in range(n+1-t)],p)
    assert mat.rank()==3*n
    print(n,mat.rank(),flush=True)


if __name__=='__main__':
    a,b,c,d1,e1=[e(i) for i in range(5)]
    assert c*c-b*d1==F(109583,48)
    assert c**3-2*b*c*d1+b*b*e1+a*d1*d1-a*c*e1==F(118991281,384)
    for n in (2,4,6,10,14,22,26,34,50,98,242):
        test(n)
