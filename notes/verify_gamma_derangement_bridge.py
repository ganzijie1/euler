from math import comb, factorial as fac
from verify_gamma_derangement_hp import row, R


def pair(n,k):
    H=[R(0)]
    for j in range(1,n+k+1):
        H.append(H[-1]+R(1,j))
    A=B=R(0)
    for j in range(n+1):
        w=comb(n,j)**2*fac(j)*comb(k+j,j)
        B+=w
        A+=w*(2*H[n-j]+H[k+j]-2*H[j])
    return A,B


if __name__=="__main__":
    count=0
    for a in (1,2,5,9,24,64,103):
        p,q=pair(a,0)
        r,t=pair(a-1,0)
        for m in range(1,16):
            for s in range(3):
                n,k=a+m,2*m+s-1
                h,u,v=row(a,m,s)
                A,B=pair(n,k)
                c=R((-1)**(m+k)*fac(a)**2*fac(k),fac(n)**2*fac(m))
                assert c*B==u*q-a*a*v*t
                assert c*A==u*p-a*a*v*r-h-v
                count+=1
    print(count)
