from flint import nmod_mat
from math import lcm


def test(scales,L,p=1000003,J=117,verbose=False):
    pts=[(a,i) for a in scales for i in range(a*L)]
    d=2*lcm(*scales)
    table=[]
    for a,b in pts:
        table.append({-(2*b+i)*(d//(2*a)): c*pow(a,-1,p)%p
                      for i,c in [(0,1),(1,-4),(2,5),(4,-5),(5,4),(6,-1)]})
    poles=sorted(set().union(*table))
    mat=[]
    for x in poles:
        row=[r.get(x,0) for r in table]
        mat.append([a*d for a in row]+[a*x%p for a in row])
    A=nmod_mat(mat,p)
    N,k=A.nullspace()
    m=len(pts)
    X=nmod_mat([[(int(N[i,j])+J*int(N[i+m,j]))%p for j in range(k)] for i in range(m)],p)
    r=X.rank()
    lo=r-nmod_mat(X.tolist()[L:],p).rank()
    hi=r-nmod_mat(X.tolist()[:-L*scales[-1]],p).rank()
    if verbose:
        print(scales,L,m,len(poles),k,r,lo,hi,flush=True)
    return X.tolist()


def combine(groups,size=80,p=1000003):
    base=120*77*3
    # Lift real relations at the highest scale via nullspace over the field.
    cols=[]
    for scales,L in groups:
        a=scales[-1]
        n=L*a
        for shift in range(0,size-n+1,a):
            assert base%a==0
            x=test(scales,L,p,(base+shift)//a)
            N,k=nmod_mat(x[:-n],p).nullspace()
            y=(nmod_mat(x[-n:],p)*N).transpose().tolist()[:k]
            cols.extend([[0]*shift+v+[0]*(size-n-shift) for v in y])
    A=nmod_mat(cols,p)
    rank=A.rank()
    kernel,num=A.nullspace()
    hit=[]
    for shift in range(size-3):
        j=base+shift
        v=[0]*shift+[j*(2*j+1),-(j+6)*(2*j+3),-j*(2*j+9),(j+6)*(2*j+11)]+[0]*(size-shift-4)
        if all(sum(x*int(kernel[i,k]) for i,x in enumerate(v) if x)%p==0 for k in range(num)):
            hit.append(shift)
    print("combined",size,rank,hit)


if __name__=="__main__":
    for scales in [[1,2,4],[1,2,3,6],[1,2,4,8],[1,2,3,4,6,12]]:
        for l in (6,12):
            test(scales,l,verbose=True)
    combine([([1,2],6),([1,3],6),([1,2,4],6),([1,2,3,6],6),([1,2,3,4,6,12],6)],96)
