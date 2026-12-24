from verify_gamma_tree_index import rows, factorial, lcm, fmpz_mat
from math import log

def pairs(n,N,base=8,embed=True):
    data=list(rows(n,N))
    D=factorial(N)*lcm(*range(1,N+1))
    eq=fmpz_mat([r[:-1] for r in data]+[[0]*(len(data[0])-2)+[-D]])
    weights=[base**(N-j) for j in range(n,N+1)]
    if embed:
        scale=base**(2*N)
        M=fmpz_mat([[v*int(i==j) for j,v in enumerate(weights)]
                    +[scale*eq[i,j] for j in range(eq.ncols())]
                    for i in range(eq.nrows())])
        L=M.lll()
    else:
        H,U=eq.hnf(transform=True)
        t=H.rank()
        M=fmpz_mat([[U[i,j]*v for j,v in enumerate(weights)]
                     for i in range(t,U.nrows())])
        L=M.lll()
    found=[]
    for i in range(L.nrows()):
        if any(L[i,j] for j in range(len(weights),L.ncols())):
            continue
        a=[int(L[i,j]//v) for j,v in enumerate(weights)]
        assert all(L[i,j]==c*v for j,(c,v) in enumerate(zip(a,weights)))
        out=(fmpz_mat([a])*fmpz_mat(data)).entries()
        assert not any(out[:-2]) and out[-2]%D==0
        A,B=int(out[-1]),int(out[-2]//D)
        if A or B:
            cost=sum(abs(c)*v for c,v in zip(a,weights))
            found.append((log(cost)/N-log(base),A,B,a))
    found.sort()
    if not found:
        return []
    first=found[0]
    for r in found:
        if first[1]*r[2]!=first[2]*r[1]:
            return [first,r]
    return [first]

if __name__=='__main__':
    for N in (20,28,36,44,52,60,68,76,84,92,100):
        n=49*N//100
        print(N,[round(r[0],4) for r in pairs(n,N)],flush=True)
