"""Check the first-order residue equations and the two projection coordinates."""
from flint import nmod_mat
from sympy import primerange
from gamma_jacobi_log import valuation, search
from math import comb


def check(p, lift=False):
    h = (p-3)//8
    cols = list(range(h+1,p-h+1))+[p+1]
    primes = list(primerange(2,p+1))
    rows = [[valuation(s,ell) if ell<=p-h else pow(s-ell,-1,p)
             for s in cols] for ell in primes]
    matrix = nmod_mat(rows,p)
    assert matrix.rank() == len(primes)
    coords = [[1]*len(cols),[0]*(len(cols)-1)+[1]]
    assert nmod_mat(rows+coords,p).rank()==len(primes)+2
    order = p.bit_length()-2
    k = sum(q>p-h for q in primes)
    while order and 2*(k+order)>=((p-h)//2-h):
        order -= 1
    extended = rows+[[pow(s,-j,p) for s in cols] for j in range(2,order+2)]
    assert nmod_mat(extended+coords,p).rank()==len(extended)+2
    if not lift:
        return
    residues = []
    for _,s,a,w in search(p,True,h,p-h,graph=True):
        coeffs = [sum((-1)**j*comb(m,j)*comb(p+m-j,m)*x
                      for m,x in enumerate(w,h) if m>=j)
                  for j in range(p+1)][::-1]
        assert all(x%p==0 for x in coeffs)
        assert all(x%(p*p)==0 for x in coeffs[p-h:p])
        q = [coeffs[i-1]//p%p for i in cols]
        assert sum(q)%p==s//p%p and q[-1]==a%p
        residues.append(q)
    image = nmod_mat(residues,p)
    assert image.rank()==len(cols)-len(primes)
    assert (image*matrix.transpose()).rank()==0


if __name__=='__main__':
    primes=list(primerange(11,502))
    for p in primes:
        check(p,p<54)
    print(len(primes),'prime levels checked, including',
          sum(p<54 for p in primes),'with exact integer kernels')
