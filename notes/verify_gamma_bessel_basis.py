from flint import fmpq as Q,fmpz_mat
from math import factorial as f,lcm
from check_gamma_bessel_period import pair
from verify_gamma_bessel_five import P


def triple(n,full=False):
    H=[Q(0)]
    for j in range(1,2*n+1):
        H.append(H[-1]+Q(1,j))
    W=[0,0]
    A=[0,0]
    Z=[0,0]
    C=[0,0]
    for k in range(n+1):
        b=(f(n+k)//(f(k)*f(n-k)))**2
        c=2*b*(H[k]-H[n+k]-H[n-k])
        for t,(v,w) in enumerate([(b,c),(-k*b,b-k*c)]):
            W[t]+=v
            C[t]+=w
            for i in range(k+1):
                r=(w+2*H[i]*v)/f(i)**2
                A[t]+=r
                Z[t]+=Q(v,f(i)**2)-i*r
    def det(a,b):
        v=a[0]*b[1]-a[1]*b[0]
        assert v.q==1
        return int(v)
    values=det(W,A),det(W,Z),det(A,Z)
    if full:
        return values+(A[0]*C[1]-A[1]*C[0],Z[0]*C[1]-Z[1]*C[0])
    return values


if __name__=='__main__':
    T=[triple(n) for n in range(45)]
    print(T[:3],fmpz_mat(T[:3]).det())
    rows=[[(a-b)//lcm(i-j,i+j+1) for a,b in zip(T[i],T[j])]
          for i in range(5) for j in range(i)]
    assert fmpz_mat(rows+[T[0]]).hnf().tolist()[:3]==[[1,0,1],[0,2,0],[0,0,2]]
    for n,row in enumerate(T):
        assert row[0]==pair(n)[0]
        for j in range(n):
            assert all((u-v)%(2*lcm(n-j,n+j+1))==0 for u,v in zip(row,T[j]))
    for n in range(-2,len(T)-5):
        for j in range(3):
            assert not sum(p*T[abs(2*(n+i)+1)//2][j] for i,p in enumerate(P(n)))
    print('OK')
