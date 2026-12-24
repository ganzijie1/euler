from math import factorial as f,lcm
from fractions import Fraction as Q

def data(N,b):
    D=f(N)
    H=[Q(0)]
    U=[Q(0)]
    for j in range(1,N+1):
        U.append(U[-1]+H[-1]/j)
        H.append(H[-1]+Q(1,j))
    J=sum((-b)**j*(D//f(j)) for j in range(N+1))
    for h in range(2):
        T=sum((-b)**j*f(j)*H[j]**h for j in range(N))
        E=-sum(Q((-b)**j,f(j)*j**(1+h)) for j in range(1,N))
        R=sum(Q((-b)**j*f(N-j),D*j)*(1 if h==0 else H[N-j]+Q(1,j)) for j in range(1,N))
        C=E-Q(J,b*D)*T-(H[N] if h==0 else U[N])+R
        assert (C*lcm(*range(1,N+1))**h).denominator==1
        yield int(T),C,R

if __name__=='__main__':
    print(sum(len(list(data(n,b))) for n in range(2,102) for b in (-1,1)))
