"""Exact squared relative projection onto the full real kernel."""
from math import comb, sqrt
from flint import fmpz_mat
from sympy import primerange


def measure(p):
    N,h,L = 6*p,p-1,p+1
    T = N-1
    orders = range(h,N-L+1)
    cols = []
    for prime in primerange(N+1):
        terms = []
        power = prime
        while power <= N:
            terms.extend((N-t,comb(t+h-1,h)) for t in range((L+power-1)//power*power,N+1,power))
            power *= prime
        cols.append([comb(T,k)*sum((-1)**(k-j)*comb(k,j)*v for j,v in terms if j<=k)
                     for k in orders])
    mat = fmpz_mat(cols)
    gram = mat*mat.transpose()
    sums = mat*fmpz_mat(len(orders),1,[1]*len(orders))
    coeff = gram.solve(sums)
    rsq = 1-(sums.transpose()*coeff)[0,0]/len(orders)
    assert 0 <= rsq <= 1
    print(p,len(orders),len(cols),sqrt(int(rsq.p)/int(rsq.q)),flush=True)


if __name__ == '__main__':
    for p in (7,11,13,17,19,23,29,31,37,53,79,101):
        measure(p)
