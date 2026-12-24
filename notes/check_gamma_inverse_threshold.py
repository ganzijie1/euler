from math import comb,prod,lcm,factorial
from sympy import Matrix,factorint,primerange
from sympy.matrices.normalforms import hermite_normal_form


def threshold(d):
    q=[1]
    for p in primerange(2,d+2):
        i=p
        while i<=d+1:
            q.append(i)
            i*=p
    return max(u*(d+2-u) for u in q)


def stronger(d):
    return max([threshold(d)]+[p*(d+3-p) for p in primerange(3,d+2) if d-p+2<=p*(p-1)])


def mass(d,m,logs):
    # Multiply each row by its own denominator.
    D=lcm(*range(1,m+1))
    mat=[[1]*m]+[[(D//i)**j for i in range(1,m+1)] for j in range(1,d+1)]
    if logs:
        for p in primerange(2,m+1):
            mat.append([factorint(i).get(p,0) for i in range(1,m+1)])
    a=Matrix(mat)
    pivots=a.rref()[1]
    if len(pivots)!=len(mat):
        return None
    mod=abs(int(a[:,pivots].det(method='domain-ge')))
    h=hermite_normal_form(a,D=mod)
    return int(h[0,0])


def run(d):
    x=threshold(d)
    y=stronger(d)
    assert mass(d,x,False)==1 and mass(d,x-1,False)!=1
    assert mass(d,y-1,True)!=1
    for m in range(y,3*y+1):
        if mass(d,m,True)==1:
            print(d,x,y,m,flush=True)
            return
    print(d,x,y,'>',3*y,flush=True)


if __name__=='__main__':
    for d in range(2,15):
        run(d)
