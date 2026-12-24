"""Check the normalized minor using rational coefficients and reduction."""
from flint import fmpq as Q, fmpq_mat, nmod_mat
from math import prod
from itertools import combinations

def check(p,c):
    size=p*(2*p+1)
    a,h=[Q(1)],[Q(1)]
    def strip(k):
        while k%p==0:
            k//=p
        return k
    def red(x):
        return int(x.p)*pow(int(x.q),-1,p)%p
    for n in range(1,size):
        a.append(sum((c+Q(1,j))*a[n-j] for j in range(1,n+1))/n)
        h.append(sum((c+Q(1,strip(j)))*h[n-j] for j in range(1,n+1))/n)
    T=[[red(h[p*i+j]) for j in range(p)] for i in range(p)]
    for d in range(1,p+1):
        for J in (list(range(d)),list(range(p-d,p))):
            I=list(range(d-1))+[2*p]
            D=fmpq_mat([[a[p*i+j]/a[p*i] for j in J] for i in I]).det()
            V=prod(j-i for i,j in combinations(I,2))
            y=red(D/(p**(d*(d-1))*V))
            z=int(nmod_mat([[row[j] for j in J] for row in T[:d]],p).det())
            assert y==z
    print(p,c,nmod_mat(T,p).rank(),int(nmod_mat(T,p).det()),flush=True)
if __name__=='__main__':
    for p in [2,3,5,7,11]:
        for c in [Q(0),Q(1),Q(-1),Q(3,13)]:
            check(p,c)
