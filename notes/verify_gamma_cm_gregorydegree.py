from math import gcd,lcm,comb
from fractions import Fraction as F
from flint import fmpz_mat

def basis(m):
    b=[F(1)]
    for i in range(1,m):
        b.append(-sum(b[i-j]/(j+1) for j in range(1,i+1)))
    rows=[]
    for j in range(2*m-1):
        vals=[F(1)]
        for n in range(1,m):
            vals.append((-b[n]-1+((j+1) if n%(j+1)==0 else 0))/n)
        rows.append(vals)
        b=[x-y for x,y in zip(b,[0]+b)]
    return rows

def lattice(rows,d,m):
    q=lcm(*(x.denominator for a in rows[:d+1] for x in a))
    mat=[[int(q*x) for x in a[1:]]+[1] for a in rows[:d+1]]
    mat.extend([[q*int(i==j) for j in range(m-1)]+[0] for i in range(m-1)])
    return int(fmpz_mat(mat).hnf()[m-1,m-1])

def test(m):
    from verify_gamma_cm_gregorybuild import build
    goal=build(m)[0]
    rows=basis(m)
    lo,hi=-1,2*m-2
    while hi-lo>1:
        mid=(lo+hi)//2
        n=lattice(rows,mid,m)
        assert n%goal==0
        if n==goal:hi=mid
        else:lo=mid
    assert lattice(rows,hi,m)==goal
    print(m,hi,goal,flush=True)
if __name__=='__main__':
    for m in range(2,32):
        test(m)
