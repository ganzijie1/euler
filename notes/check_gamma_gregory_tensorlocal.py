from check_gamma_gregory_tensorbranch import moments,local
from sympy import primerange


def check(N):
    dmax=12
    C=moments(N,dmax)
    lo=hi=both=0
    for p in primerange(5,N+2):
        for d in sorted(set((1,2,3,min(dmax,N//(p-1)+1)))):
            coords=[]
            list(local(p,C[:d],d,N,coords))
            for n,row in enumerate(coords,1):
                for j,v in enumerate(row,1):
                    low=p>j+2 and j*p+1<=n
                    high=d>=n//(p-1)
                    if low:
                        assert v>=2,(n,p,d,j,v)
                        lo+=1
                    if high:
                        assert v<=2,(n,p,d,j,v)
                        hi+=1
                    if low and high:
                        both+=1
                    if j*(p-1)>n:
                        assert v==0
    print(lo,hi,both,flush=True)


if __name__=='__main__':
    check(72)
