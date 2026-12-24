"""Certificates for small rows and their rank at one."""
from flint import fmpz_mat as Z, fmpq as Q
from math import comb,factorial,lcm

def experiment(n,m,L,c):
    H = [Q(0)]
    for i in range(1,n+1):
        H.append(H[-1]+Q(1,i))
    U = [comb(n,i)**2*factorial(i)*(2*H[n-i]-H[i]-c) for i in range(n+1)]
    V = [i*U[i]+comb(n,i)**2*factorial(i) for i in range(n+1)]
    files = [[1],U,V]
    k = 3*(m+1)
    D = lcm(*range(1,n+m+2))**2*c.denominator
    def value(i,col,j):
        r = j-i
        if not 0<=r<len(files[col]): return 0
        v = Q(D*factorial(i),factorial(j))*files[col][r]
        assert v.denominator==1
        return v.numerator
    M = Z([[value(i,col,j) for j in range(L)] for i in range(m+1) for col in range(3)])
    A,T = M.hnf(transform=True)
    r = M.rank()
    K = Z(T.tolist()[r:]).lll()
    assert (K*M).is_zero() and K.rank()==k-r
    rows = sorted(K.tolist(),key=lambda row:max(map(abs,row)))
    ev = []
    data = []
    for j,row in enumerate(rows):
        v = [sum(factorial(i)*row[3*i+s] for i in range(m+1)) for s in range(3)]
        if Z(ev+[v]).rank()>len(ev):
            ev.append(v)
            data.append((j+1,int(max(map(abs,row))).bit_length()))
    assert len(ev)==(3 if L<=n+m else 2)
    if n==2*m and L==n+m+1:
        from math import gcd
        E = Z(ev)
        index = gcd(*(int(E[0,i]*E[1,j]-E[1,i]*E[0,j]) for i,j in ((0,1),(1,2),(2,0))))
        print(n,'basis bits',data,'individual gcd bits',[gcd(*map(int,row)).bit_length() for row in ev],'index bits',index.bit_length(),flush=True)
    else:
        print(n,m,L,k-r,data,flush=True)
if __name__=='__main__':
    for n in [12,18,24,30,36,42]:
        m = n//3
        experiment(n,m,3*m-m//2,Q(577,1000))
        m = n//2+3
        experiment(n,m,n+m+1,Q(577,1000))
        experiment(n,n//2,n+n//2+1,Q(577,1000))
