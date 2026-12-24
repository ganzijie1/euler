from flint import nmod_mat
from verify_gamma_sondow_cubic import rows


def test(n,r,p=1000000007):
    u=rows(n,0)[0]
    m=2*(r+n)+1
    vals=[sum(t*pow(j+i+1,-1,p) for j,t in enumerate(u))%p for i in range(m+r)]
    for i in range(m+r-2):
        z=i+1
        assert ((z+n)*vals[i]-3*(z+1+2*n)*vals[i+1]+2*(z+2+3*n)*vals[i+2])%p==0
    def rank(w):
        return nmod_mat([[vals[h+i]*vals[k+i]%p for i in range(m)]
                         for h in range(r+1) for k in range(h,min(h+w,r)+1)],p).rank()
    assert rank(2)==min(3*r,m)
    if n<=12:
        assert rank(r)==rank(2)


if __name__=='__main__':
    for n in (2,4,6,8,10,12,16,24,36,48):
        for r in (1,3,n,n+2,2*n,2*n+1,2*n+2,3*n):
            test(n,r)
        print(n,'ok',flush=True)
