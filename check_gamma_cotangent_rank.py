from flint import nmod_poly, nmod_mat


def verify(p,M):
    X=nmod_poly([0,1],p)
    ms=[m for m in range(1,M+1) if m%p]
    den=[1-X**m for m in ms]
    D=nmod_poly([1],p)
    for f in den:
        D*=f**p
    rows=[]
    for m,f in zip(ms,den):
        a=-(X**m)
        H=m*(a*(D//f)-a**p*(D//(f**p)))
        rows.append([int(H[j]) for j in range(D.degree()+1)])
    rank=nmod_mat(rows,p).rank()
    assert rank==len(ms)
    print(p,M,rank,D.degree())


if __name__=='__main__':
    for p in (5,7,11,13,17,19):
        verify(p,40)
