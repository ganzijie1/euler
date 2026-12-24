from flint import fmpz_mat
from math import comb


def rows(d):
    result=[]
    for a in range(1,d):
        if d%a:
            continue
        k=d//a
        for b in range(2*a-1):
            v=[0]*(2*d+1)
            for j,w in enumerate((1,4,1)):
                v[k*(b+j)]+=k*w
                for i in range(k):
                    v[k*b+j+2*i]-=w
            result.append(v)
    return result


if __name__=="__main__":
    for d in (12,24,36,60):
        A=fmpz_mat(rows(d))
        B=fmpz_mat([[i**k for k in range(4)]+[max(0,i-d)**2] for i in range(2*d+1)])
        assert B.rank()==5 and (A*B).rank()==0 and A.rank()==2*d-4
        print(d,A.nrows(),A.ncols(),A.rank())
    assert [sum((-1)**i*comb(6,i)*max(0,i-h)**2 for i in range(7))
            for h in range(1,6)]==[-1,2,0,-2,1]
