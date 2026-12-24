"""Test whether sparse differences survive the local trapezoid constraints."""
from check_gamma_grid_exact import aligned,target
from flint import nmod_mat
from sympy import divisors
from sys import argv

def test(q,k,first):
    p=1000003
    a=nmod_mat([[t%p for t in v] for v in aligned(q,k,first)],p)
    ker,d=a.nullspace()
    print(q,k,first,d,flush=True)
    for j in [6,12]:
        if q<4*j*k:
            continue
        M=nmod_mat([[ker[j*i,l] for l in range(d)] for i in range(q//j+1)],p)
        b=nmod_mat([[t%p for t in v] for v in target(q//j,k)],p)
        c=b*M
        print(j,c.rank(),[i for i,row in enumerate(c.tolist()) if any(row)][:50],flush=True)
    print()

if __name__=='__main__':
    for n in argv[1:]:
        test(int(n),3,True)
