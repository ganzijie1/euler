from flint import fmpq, fmpz_mat
from math import gcd


def bezout(a,b):
    if not b:
        return (1 if a>0 else -1),0
    x,y=bezout(b,a%b)
    return y,x-a//b*y


def verify(p,s,degrees):
    v=[1]
    old=[]
    for i,d in enumerate(degrees):
        n=p**(s+i)
        x=fmpq.harmonic(n-1)-fmpq.harmonic(n//p-1)/p
        a,b=int(x.p),int(x.q)
        r=len(v)
        j=max(range(r),key=lambda h:abs(v[h]))
        unit=[0]*r
        unit[j]=1
        mat=fmpz_mat(old+[unit])
        inv=mat.inv()
        def lift(u):
            cur=0
            z=[]
            for vi in v:
                h,l=bezout(cur,vi)
                z=[h*w for w in z]+[l]
                cur=gcd(cur,vi)
            assert cur==1
            z=[u*w for w in z]
            coords=fmpz_mat([z])*inv
            for k,row in enumerate(old):
                c=coords[0,k]
                q=(2*int(c.p)+int(c.q))//(2*int(c.q))
                z=[w-q*t for w,t in zip(z,row)]
            assert sum(w*t for w,t in zip(v,z))==u
            return z
        pair=lift(-a)+lift(b)
        rows=[[0]*(l*r)+row+[0]*((d-l)*r) for l in range(d+1) for row in old]
        rows.extend([0]*(l*r)+pair+[0]*((d-l-1)*r) for l in range(d))
        v=[a**l*b**(d-l)*w for l in range(d+1) for w in v]
        old=rows
        R=fmpz_mat(rows)
        assert (R*fmpz_mat([v]).transpose()).is_zero()
        assert (R*R.transpose()).det()==sum(w*w for w in v)
    print(p,s,degrees,len(old),max(abs(w).bit_length() for row in old for w in row))


if __name__=='__main__':
    for args in [(2,2,[1]*4),(3,1,[2]*3),(3,2,[1,2,1]),(5,1,[4,4]),(3,1,[3,3]),(2,2,[2]*3)]:
        verify(*args)
