from sympy import primerange
from verify_gamma_bt_binetedge import moments


def det_unit(mat,p,prec=10):
    # Return valuation and leading unit, with an explicit precision check.
    v,unit=0,1
    while mat:
        for _ in range(prec):
            pos=next(((i,j) for i,row in enumerate(mat)
                      for j,x in enumerate(row) if x%p),None)
            if pos is not None:
                break
            mat=[[x//p for x in row] for row in mat]
            prec-=1
            v+=len(mat)
        else:
            raise ArithmeticError('precision exhausted')
        i,j=pos
        r=mat.pop(i)
        x=r.pop(j)
        unit=unit*(-1)**(i+j)*x%p
        mod=p**prec
        inv=pow(x,-1,mod)
        for row in mat:
            m=row.pop(j)*inv%mod
            row[:]=[(a-m*b)%mod for a,b in zip(row,r)]
    return v,unit


def check(p,c,limit):
    h=p//2
    mod=p**10
    scaled=[x*p**3 for x in c[:3*h]]
    a=[x.numerator*pow(x.denominator,-1,mod)%mod for x in scaled]
    assert all((x+4*(k==p)-8*(k==p+1))%p==0 for k,x in enumerate(a))
    out=[]
    for d in range(min(limit,(h-2)//2)+1):
        n=h+d+1
        v,u=det_unit([a[i+1:i+n+1] for i in range(n)],p)
        w,t=det_unit([a[i+2:i+n+1] for i in range(1,n)],p)
        e=3+w-v
        out.append(e)
        if d==0:
            if h%2:
                assert e==2 and (u+4*t)%p==0
            else:
                assert e>=3
        elif d<=3:
            num,den=[None,(39,4),(246,31),(8,1)][d]
            if num%p and den%p:
                assert e==1 and (u*den-t*num)%p==0,(p,d,e,u,t)
            elif num%p:
                assert e>=2
            else:
                assert e<=0
        else:
            assert v>=n-4
            if v==n-4:
                assert e==1 and (u-8*t)%p==0
            else:
                residue=u*pow(t,-1,p)%p
                print('singular',p,d,v-n+4,e,residue)
                if d==8 and p in (59,71):
                    assert e==1 and residue=={59:33,71:22}[p]
    return out


if __name__=='__main__':
    c=moments(150)
    for p in primerange(7,102):
        print(p,check(p,c,10))
