from math import isqrt
from flint import nmod_mat
from verify_gamma_bt_flag import rows


def check(n,m):
    data = rows(n,m)
    M = 2**m.bit_length()
    counts = [0,0]
    for p in range(m+3,2*n-2):
        if any(p%k==0 for k in range(2,isqrt(p)+1)):
            continue
        a = p-m
        b = (p-1)//2
        hit = min(M%p,(-M)%p)>=a
        for j in range(1,min(n//5,(a-1)//2)+1):
            high = [data[k] for k in range(j+1,b+1)]
            # Every high row is available, even if its lower-degree
            # central polynomial has been replaced by the cardinal basis.
            assert nmod_mat(high,p).rank()==nmod_mat(high+[data[j]],p).rank(),(n,p,j)
            counts[int(hit)]+=1
    return counts


if __name__=="__main__":
    for n in (32,40,64,65,80,100):
        for m in (n+1,n+4):
            print(n,m,check(n,m),flush=True)
