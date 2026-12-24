from flint import fmpz_mat as Z,fmpq as Q
from math import lcm
from verify_gamma_bessel_five import P


def rows(N):
    E=[[Q(i==j) for i in range(6)] for j in range(6)]
    L=[]
    for j in range(3):
        L.append([sum(a*E[abs(2*(j-2+i)+1)//2][r] for i,a in enumerate(P(j-2))) for r in range(6)])
    for n in range(1,N-4):
        x=n+3
        p=P(n)
        v=[x*(x*x-4)*(x*x-9)*Q(1,24),-x*(x*x-1)*(x*x-9)*Q(1,30),x*(x*x-1)*(x*x-4)*Q(1,120)]
        E.append([(sum(v[j]*L[j][r] for j in range(3))-sum(p[j]*E[n+j][r] for j in range(5)))/p[-1] for r in range(6)])
    return E


def lattice(N):
    E=rows(N)
    U=Z([[int(i==j) for i in range(6)] for j in range(6)])
    values=[]
    for n,e in enumerate(E):
        den=lcm(*(int(v.q) for v in e))
        y=U*Z([[int(v*den)] for v in e])
        values.append((y,den))
        for j in [None]+list(range(n)):
            y,den=values[-1]
            if j is None:
                a,m=y,den
            else:
                b,t=values[j]
                a,m=t*y-den*b,t*den*lcm(n-j,n+j+1)
            v=[int(w)%m for w in a.entries()]
            if not any(v):
                continue
            H,T=Z([[w] for w in v+[m]]).hnf(transform=True)
            B=Z([[T[i,j] for j in range(6)] for i in range(1,7)])
            U,W=(B*U).lll(transform=True)
            A=W*B
            values=[(A*w,t) for w,t in values]
        y,t=values[-1]
        values[-1]=(Z([[int(w)//t] for w in y.entries()]),1)
        if n in [10,20,35,60,100,N]:
            print(n,[max(int(abs(x)).bit_length() for x in row) for row in U.tolist()])
            print([row for row in U.tolist() if max(abs(x) for x in row)<10**13])
    return U


if __name__=='__main__':
    lattice(150)
