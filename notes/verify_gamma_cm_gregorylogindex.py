from math import gcd, comb
from verify_gamma_cm_gregoryterminal import data


def index(N):
    T,D,b=data(N)
    scale = D[1]
    z=[int(x*scale) for x in T[1:]]
    V=[0]
    g=scale
    for i in range(1,N):
        V.append(sum((-1)**j*comb(i,j)*z[j-1] for j in range(1,i+1))%g)
        for t in range(2,int((i+1)**.5)+1):
            if (i+1)%t==0:
                g=gcd(g,V[i]-V[t-1]-V[(i+1)//t-1])
        if g==1:
            break
    return g,b[0]


if __name__=='__main__':
    from sympy import primerange
    exceptional={p*(p-1)+1:p for p in primerange(3,24)}
    for N in sorted(set(range(4,301)) | set(exceptional)):
        g,b=index(N)
        if g>1:
            print(N,g,b,flush=True)
        assert g==exceptional.get(N,1)
    print('ok')
