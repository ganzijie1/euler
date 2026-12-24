from itertools import product
from flint import nmod_mat


def basis(D,d):
    triple=[(i,j,D-i-j) for i in range(D+1) for j in range(D+1-i)]
    return [sum(t,()) for t in product(triple,repeat=d)]


def check(d,D,m,p=1000000007):
    mon=basis(D,d)
    pos={a:j for j,a in enumerate(mon)}
    out={a:j for j,a in enumerate(basis(D+1,d))}
    k=2*len(mon)
    h=k-len(basis(D-1,d))
    C=[1] if d==1 else [4,-3]
    K=[(i+1)**3 for i in range(d)]
    # Coefficient matrices for the map at z=0.
    map0=[[0]*k for _ in out]
    for j,a in enumerate(mon):
        b=list(a)
        for i in range(d):
            b[3*i]+=1
        map0[out[tuple(b)]][j]=1
        for i in range(d):
            c=b.copy()
            c[3*i]-=1
            c[3*i+1]+=1
            map0[out[tuple(c)]][j+len(mon)]=-C[i]
    assert nmod_mat(map0,p).rank()==h
    # Test the differential recurrence on a generic row.
    row={(j,j%2,a):1+j for j,a in enumerate(mon)}
    rows=[]
    small=[]
    for it in range(k+15):
        col=[0]*k
        new={}
        def add(k0,v):
            new[k0]=(new.get(k0,0)+v)%p
        for (j,part,a),v in row.items():
            col[part*len(mon)+pos[a]]+=v*pow(512,j,p)
            add((j,part,a),j*v)
            if part:
                add((j,0,a),sum(C)*v)
            for u,n in enumerate(a):
                if not n:
                    continue
                b=list(a)
                b[u]-=1
                b[u-1 if u%3 else u+2]+=1
                add((j+int(u%3==0),part,tuple(b)),-v*n*(K[u//3] if u%3==0 else 1))
        rows.append([v%p for v in col])
        small.append([sum(v for a,v in zip(mon,col[i:i+len(mon)])
                          if not any(n for j,n in enumerate(a) if j%3))%p
                      for i in [0,len(mon)]])
        row={a:v for a,v in new.items() if v}
    assert nmod_mat(rows,p).rank()==k
    assert nmod_mat(small,p).rank()==2
    print(d,D,k,h,flush=True)


if __name__=='__main__':
    for d,D in [(1,1),(1,2),(1,3),(1,4),(2,1),(2,2)]:
        check(d,D,1)
