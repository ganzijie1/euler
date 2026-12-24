from verify_gamma_digamma_spectrum import R,Mat
from fractions import Fraction


def v(x):
    return int(x.p&-x.p).bit_length()-int(x.q&-x.q).bit_length()


def roots(coeff):
    hull=[]
    for i,x in enumerate(coeff):
        if not x:
            continue
        y=v(x)
        while len(hull)>1:
            a,b=hull[-2]
            c,d=hull[-1]
            if (y-d)*(c-a)>(d-b)*(i-c):
                break
            hull.pop()
        hull.append((i,y))
    r=[]
    for (i,y),(j,z) in zip(hull,hull[1:]):
        r.extend([Fraction(y-z,j-i)]*(j-i))
    return r


def check(N):
    H=[R(0)]
    for j in range(1,2*N):
        H.append(H[-1]+R(1,j))
    for n in range(2,N+1):
        M=Mat([[H[i+n]-2*H[i]+H[n-1-i] if i==j else R(1,j-i)
                for j in range(n)] for i in range(n)])
        I=Mat([[int(i==j) for j in range(n)] for i in range(n)])
        a=n
        vals=[]
        while a:
            k=(a-1).bit_length()
            vals+=([-k]*(2*a-2**k))
            a=2**k-a
        assert sorted(roots(M.charpoly().coeffs()))==sorted(vals)
        m=2**((n-1).bit_length())
        offsets=roots((m*M-3*I).charpoly().coeffs())
        assert sum(x==Fraction(3,2) for x in offsets)==max(0,4*n-3*m)
        assert sum(x>=Fraction(3,2) for x in offsets)==2*n-m
    print(N-1)


if __name__=='__main__':
    check(48)
