from fractions import Fraction as F
from sympy import Matrix, Rational
from verify_gamma_bt_binetmom import coefficients
import mpmath as mp


def moments(bound):
    row = [b for b,_ in coefficients(bound)]
    c = [F(0),F(0)]
    for k in range(1,bound+1):
        row = [y-x for x,y in zip(row,row[1:])]
        if k>=2:
            c.append((-1)**(k+1)*row[0])
    return c


def v(q):
    val = lambda x: (int(x)&-int(x)).bit_length()-1
    return val(q.p)-val(q.q)


def edge(n,c):
    h = Matrix(n,n,lambda i,j:c[i+j+1])
    a = h.det(method='domain-ge')
    b = h[1:,1:].det(method='domain-ge')
    upper = (Rational(11,9)+a/b)/2
    if n>=4 and n&(n-1)==0:
        t = n.bit_length()-2
        assert v(a)==n*(n-1-t)
        assert v(b)==(n-1)*(n-t)
        assert v(upper)==-t-1
    return upper


if __name__=='__main__':
    mp.mp.dps=80
    c=moments(64)
    for n in [2,3,4,5,6,7,8,12,16,24,32]:
        q=edge(n,c)
        err=mp.mpf(int(q.p))/int(q.q)-mp.euler
        assert err>0
        print(n,v(q),int(q.q).bit_length(),float(err),float(err*n**4*mp.log(n)**2))
