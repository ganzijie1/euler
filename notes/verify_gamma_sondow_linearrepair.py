from flint import fmpz_mat
from verify_gamma_sondow_spline import rows


def coefficients(a,b,d=72):
    """4 K_(az+b), indexed from 0 through 2*d."""
    assert d%(2*a)==0 and 0<=b<=2*a-6
    out=[[0]*(2*d+1) for _ in range(3)]
    for offset,(sign,shift) in enumerate(((1,0),(-1,6),(-1,0),(1,6))):
        c=(1,3,9,11)[offset]
        # K = 2 j(2j+1) X_j - 2(j+6)(2j+3) X_{j+1}
        #     - 2 j(2j+9) X_{j+2} + 2(j+6)(2j+11) X_{j+3}.
        poly=[(b+shift)*(2*b+c),a*(4*b+2*shift+c),2*a*a]
        for i,r in enumerate([1,-4,5,0,-5,4,-1]):
            col=(2*(b+offset)+i)*(d//(2*a))
            for e,x in enumerate(poly):
                assert 4*x*r*d%a==0
                out[e][col]+=sign*4*x*r*d//a
    return out


def check():
    d=72
    grid=rows(d)
    M=fmpz_mat(grid)
    assert M.rank()==2*d-4
    good=bad=0
    for b in range(12):
        for a in (12,6,18):
            if a!=12 and b not in (7,8,10,11):
                continue
            r=coefficients(12,b)
            if a!=12:
                other=coefficients(a,a+b-12)
                r=[[4*x-(a//6)**2*y for x,y in zip(row,col)]
                   for row,col in zip(r,other)]
            assert all(d*d*x-i*d*y+i*i*z==0 for i,(x,y,z) in enumerate(zip(*r)))
            s=[i*c for i,c in enumerate(r[2])]
            ok=fmpz_mat(grid+[s]).rank()==M.rank()
            assert ok==(a!=12 or b not in (7,8,10,11))
            good+=int(ok)
            bad+=int(not ok)
    print("grid rank",M.rank(),"passed",good,"expected exclusions",bad)


if __name__=="__main__":
    check()
