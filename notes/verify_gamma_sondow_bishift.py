from math import lcm,log
from flint import fmpz_mat, nmod_mat
from sympy import primerange,factorint
from verify_gamma_sondow_cubic import rows


def matrix(n,r):
    u=rows(n,0)[0]
    ps=list(primerange(3,3*n+r+1))+[2]
    facts=[factorint(i) for i in range(1,3*n+r+1)]
    L=lcm(*range(1,2*n+r+1))
    out=[]
    for t in range(r+1):
        diff=[0]*(3*n+t+2)
        for i in range(n,3*n+1):
            for j in range(n,3*n+1):
                k=j+t
                if k!=i:
                    d=u[i]*u[j]*(L//(k-i))
                    diff[i+1]-=d
                    diff[k+1]+=d
        w=[]
        v=0
        for j in range(n+1,3*n+t+1):
            v+=diff[j]
            w.append(v)
        assert sum(w)==L*sum(u[i]*u[i-t] for i in range(n+t,3*n+1))
        for h in range(r-t+1):
            out.append([sum(c*facts[n+h+j].get(p,0) for j,c in enumerate(w)) for p in ps])
    return out


def inspect(n,r):
    V=matrix(n,r)
    rank=nmod_mat(V,1000000007).rank()
    if len(V)<len(V[0]) and rank==len(V):
        print(n,r,len(V),len(V[0]),rank,'short',flush=True)
        return
    H=fmpz_mat(V).hnf()
    g=next((abs(int(row[-1])) for row in H.tolist() if row[-1] and not any(row[:-1])),0)
    print(n,r,len(V),len(V[0]),rank,None if not g else (round(log(g//(g&-g))/n,6),g if g.bit_length()<80 else g.bit_length()),flush=True)


if __name__=='__main__':
    for n in (6,8,10,12,16,20,24,30,36,42,48,60):
        inspect(n,n//2)
