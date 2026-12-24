from math import comb,factorial
from flint import fmpz_mat as Mat, fmpz_poly as Poly
x=Poly([0,1])
def th(a):
    return x*a.derivative()

def test(ms,ls,c,N):
    D=2*len(ms)+c
    K=D*N
    def col(i,l):
        if i<c:
            return int(l==0)
        u,k=divmod(i-c,2)
        return comb(ms[u],l)*ls[u]**l*l**(1+k)
    A=Mat([[comb(l,j)*col(i,l-j) if l>=j else 0 for i in range(D) for j in range(N+1)] for l in range(K)])
    U,n=A.nullspace()
    assert n>0
    row=[Poly([sum((k+1)*int(U[i*(N+1)+j,k]) for k in range(n))*factorial(N)//factorial(j) for j in range(N+1)]) for i in range(D)]
    vals={b:[] for b in [1,2,7]}
    for t in range(D*(D+1)//2+1):
        for b,v in vals.items():
            v.append([a(b) for a in row])
        if t>=D-1 and all(Mat(v).rank()==D for v in vals.values()):
            return t-D+1
        nex=list(map(th,row))
        for i,(m,l) in enumerate(zip(ms,ls)):
            j=2*i+c
            nex[j]+=m*l*x*row[j+1]
            nex[j+1]+=row[j]+(1-l*x)*row[j+1]
        row=nex
    raise AssertionError((ms,ls,c,N))
if __name__=='__main__':
    results=[]
    for N in range(2,10):
        for c in [0,1]:
            for ls in [(1,2),(3,2),(1,3,5)]:
                for case in [0,1,2]:
                    ms=[(2*i+1+c)*N+9 for i in range(len(ls))]
                    if case==1:
                        ms=[ms[-1]]*len(ls)
                    if case==2:
                        ms=[(2*N+9)*2**i for i in range(len(ls))]
                    results.append(test(ms,ls,c,N))
    print(len(results),max(results))
