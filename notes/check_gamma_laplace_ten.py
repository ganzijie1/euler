"""Integer ten-dimensional jet test with exact postchecked reduction."""
from math import lcm,log2
from fractions import Fraction as Q
from flint import fmpz_mat

def approx(k):
    # n=2^k. Combine harmonic sums to cancel log(2).
    scale=1<<(10*k)
    n=1<<k
    def H(r):
        base=sum(scale//j for j in range(1,r))
        return Q(base,scale)+Q(1,2*r)+Q(1,12*r**2)-Q(1,120*r**4)+Q(1,252*r**6)
    return (k+1)*H(n)-k*H(2*n)

def check_lll(G,repair=False):
    # Rational Gram-Schmidt, compare with delta=3/4 and eta=1/2.
    d=[]
    mu=[]
    for i in range(10):
        row=[]
        for j in range(i):
            row.append((Q(int(G[i,j]))-sum(row[h]*mu[j][h]*d[h] for h in range(j)))/d[j])
        if repair:
            for h in reversed(range(i)):
                if abs(row[h])>Q(1,2):
                    return i,h,round(row[h])
        t=Q(int(G[i,i]))-sum(row[h]**2*d[h] for h in range(i))
        assert t>0 and all(abs(x)<=Q(1,2) for x in row)
        if i:
            assert t>=(Q(3,4)-row[-1]**2)*d[-1]
        mu.append(row)
        d.append(t)

def run(k,q=None):
    n=1<<k
    if q is None:
        q=approx(k)
    M=lcm(2520,q.denominator)
    H=[]
    for i in range(10):
        r=[0]*10
        for j in range(5):
            if i==j:
                r[j]=M
                r[j+5]=-int(M*q)
            if i>j:
                r[j+5]=(-1)**(i-j-1)*(M//(i-j))
        H.append(r)
    G=fmpz_mat([[sum(H[i][j]*H[i][l]*n**(9-i) for i in range(10))
                 for j in range(10)] for l in range(10)])
    R,U=G.lll(rep="gram",transform=True,gram="exact",eta=0.50000001)
    while True:
        fix=check_lll(R,True)
        if fix is None:
            break
        i,h,qfix=fix
        for j in range(10):
            U[i,j]-=qfix*U[h,j]
        R=U*G*U.transpose()
    assert abs(int(U.det()))==1 and U*G*U.transpose()==R
    check_lll(R)
    value,p,b=min((int(R[i,i]),int(U[i,0]),int(U[i,5])) for i in range(10) if U[i,5]%2)
    return Q(value,M*M*n**7),p,b

if __name__=="__main__":
    for k in range(3,19):
        v,p,b=run(k)
        print(k,round(log2(v),3),p,b)
