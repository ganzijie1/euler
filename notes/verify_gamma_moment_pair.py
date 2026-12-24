from flint import fmpz_poly as Poly, fmpq as R
from math import factorial as fac,prod,gcd,lcm
from sympy import factorint,n_order


def check(N):
    t=Poly([0,1])
    u,v=Poly([1]),t
    Q=[1]
    P=[u]
    D=[1]
    z=[R(0)]
    for j in range(1,2*N):
        u,v=v,t*v-j*j*u
        if j%2:
            k=(j+1)//2
            Q.append(Q[-1]*(4**k-1))
            P.append(v)
            z.append(R(4**(k*(k+1)//2)*(fac(k-1)+2*fac(2*k+1)-2*fac(2*k-1)),Q[k]))
            D.append(int((sum(v[2*i]*z[i] for i in range(1,k+1))/v[0]).q))
    count=0
    for r in range(10,N-5):
        V=prod(int(p)**e for p,e in factorint(4**r-1).items() if n_order(4,p)==r)
        pairs=[]
        for m in range(r,r+6):
            B=C=R(0)
            for j in range(m-r+1):
                k=r+j
                X=R(P[m][2*k]*4**(j*(j+1)//2),Q[j])
                B+=X*prod(range(r,k))
                C+=X*prod(range(2*r,2*k))*(2*(2*k)*(2*k+1)-2)
            for i,(b,c) in enumerate(pairs):
                J=Q[m-r]**2*(b*C-B*c)
                assert J.q==1 and J.p*lcm(D[m],D[r+i])%V==0
                assert J.p
                count+=1
            pairs.append((B,C))
    return count


if __name__=='__main__':
    print(check(55))
