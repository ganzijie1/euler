"""Eliminate degree-nine defects on rational squares."""
from math import gcd
from collections import defaultdict
from flint import nmod_mat
from sys import argv
from sympy import isprime

H=65
P=int(argv[1]) if len(argv)>1 else 1000003
assert P>4*H*H and isprime(P)
order=10
def groups():
    for d in range(1,2*H):
        buckets=defaultdict(list)
        for i in range(1,H*d+1):
            if gcd(i,d)==1:
                buckets[i*i%(d*d)].append(i)
        for r,indices in buckets.items():
            if d==1:
                for i in indices:
                    yield d,r,[i]
            else:
                for j in range(len(indices)-order):
                    yield d,r,indices[j:j+order+1]

def rows():
    for d,r,indices in groups():
        row=defaultdict(int)
        for i in indices:
            w=1
            for j in indices:
                if j!=i:
                    w=w*(i*i-j*j)%P
            w=pow(w,-1,P)
            v=i*i//(d*d)
            row[v]+=w*(d*d-r)
            row[v+1]+=w*r
            k,l=divmod(i,d)
            b=-w*d*d*pow(i,-1,P)
            if k:
                row[-k]+=b*(d-l)
            row[-k-1]+=b*l
        yield {k:x%P for k,x in row.items() if x%P}

data=list(rows())
cols=sorted({k for row in data for k in row})
ny=sum(k>=0 for k in cols)
idx={k:i for i,k in enumerate(cols)}
assert cols==list(range(-H,H*H+1))
assert len(data)==5332
print(len(data),len(cols),ny,flush=True)
A=nmod_mat(len(data),len(cols),P)
for i,row in enumerate(data):
    assert sum(a*(1 if k>=0 else -k) for k,a in row.items())%P==0
    for k,a in row.items():
        A[i,idx[k]]=a
rank=A.rank()
print(rank,ny,flush=True)
assert rank==len(cols)-1
