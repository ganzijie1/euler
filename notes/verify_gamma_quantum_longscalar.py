from flint import fmpz_mpoly_ctx,fmpz_mat,nmod_mat
from sys import argv
R=fmpz_mpoly_ctx.get(('j','h'))
j,h=R.gens()
def sequence(mask):
    G=[[R.constant(int(i==k)) for k in range(3)] for i in range(3)]
    Y=[G[0]]
    u=h
    for i,d in enumerate(mask):
        n=j+i
        s=n+u
        V=[[(s+1)**2,-2*s-1,1],[u*u,1-2*u,1],[u*u,2-2*u*n-4*u-n*n,2*n+3]]
        A,B,C=[[sum(v[x]*G[x][k] for x in range(3)) for k in range(3)] for v in V]
        if d:
            u=u+1
            Y=[[x*u**2 for x in row] for row in Y]
            G=[[c-2*(n+1+u)*b+((n+1+u)**2+2*u-1)*a for a,b,c in zip(A,B,C)],[a*u**2 for a in A],[b*u**2 for b in B]]
        else:
            G=[A,B,C]
        Y.append(G[0])
    return Y
def equations(Y,degree):
    basis=[(i,d-i) for d in range(degree+1) for i in range(d+1)]
    width=len(basis)*len(Y)
    rows={}
    for col,vec in enumerate(Y):
        for k,x in enumerate(vec):
            for (a,b),v in x.to_dict().items():
                for t,(i,l) in enumerate(basis):
                    key=(k,a+i,b+l)
                    if key not in rows:
                        rows[key]=[0]*width
                    rows[key][col*len(basis)+t]=int(v)
    return list(rows.values()),basis
def check(mask,degree):
    Y=sequence(mask)
    rows,basis=equations(Y,degree)
    p=1000000007
    M=nmod_mat(rows,p)
    U,d=M.nullspace()
    s=len(basis)
    V=nmod_mat([[pow(47,a,p)*pow(29,b,p)%p if i==l else 0 for i in range(len(Y)) for a,b in basis] for l in range(len(Y))],p)
    print(mask,degree,d,(V*U).rank(),len(Y)-3,flush=True)
def exact(mask,degree):
    rows,basis=equations(sequence(mask),degree)
    M=fmpz_mat(rows)
    U,d=M.nullspace()
    assert (M*U).is_zero()
    V=fmpz_mat([[47**a*29**b if i==l else 0 for i in range(len(mask)+1) for a,b in basis] for l in range(len(mask)+1)],)
    rank=(V*U).rank()
    print(mask,degree,d,rank,len(mask)-2,flush=True)
    assert rank==len(mask)-2
    # Continue through the first three terms after a change in modulus.
    idx=[i for i in range(len(rows[0])) if i//len(basis)<=len(mask)-3 or sum(basis[i%len(basis)])<degree]
    F=fmpz_mat([[row[i] for i in idx] for row in rows])
    Z,q=F.nullspace()
    assert (F*Z).is_zero()
    assert any(Z[i,t] for i,k in enumerate(idx) if k//len(basis)==len(mask) for t in range(q))
if __name__=='__main__' and '--scan' not in argv:
    for a in range(-1,6):
        exact([int(i!=a) for i in range(6)],6)
elif __name__=='__main__':
    for k in range(4,11):
        for a in [-1,k//2]:
            for d in (5,6,7):
                check([int(i!=a) for i in range(k)],d)
