from verify_gamma_cm_gregorydegree import basis,lattice,lcm,fmpz_mat
from verify_gamma_cm_gregorybuild import build

def mesh(rows,d,m):
    q=lcm(*(x.denominator for a in rows[:d+1] for x in a))
    mat=[[int(q*x) for x in a[1:]]+[1,int(q*sum(a[1:]))] for a in rows[:d+1]]
    mat.extend([[q*int(i==j) for j in range(m-1)]+[0,0] for i in range(m-1)])
    h=fmpz_mat(mat).hnf()
    assert h[m,m]%q==0
    return int(h[m-1,m-1]),int(h[m,m]//q)

if __name__=='__main__':
    for m in range(3,36):
        goal=build(m)[0]
        rows=basis(m)
        lo,hi=-1,2*m-2
        while hi-lo>1:
            mid=(lo+hi)//2
            if lattice(rows,mid,m)==goal:hi=mid
            else:lo=mid
        a,b=mesh(rows,hi,m)
        assert a==goal
        print(m,hi,b,flush=True)
