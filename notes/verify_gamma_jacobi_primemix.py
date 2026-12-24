"""Use the quotient norm from all derivative orders and round inside its fibers."""
from math import comb,log,lcm
from flint import arb,ctx,fmpq as Q,fmpq_mat,fmpz_mat
from verify_gamma_jacobi_primeouter import build


def basis(p,h):
    B,A=build(p,h,1)
    L=lcm(*(int(a.q) for a in A))
    C=[row+[int(a*L)] for row,a in zip(B,A)]
    C.append([0]*len(B[0])+[-L])
    s=1<<(4*p)
    X=fmpz_mat([[s*x for x in row]+[int(i==j) for j in range(len(A))]
                for i,row in enumerate(C)]).lll()
    ker=[row[-len(A):] for row in X.tolist() if not any(row[:-len(A)])]
    assert len(ker)==len(A)-len(B[0])
    return fmpz_mat(ker),B,A


def test(p):
    h=p//5
    U,B,A=basis(p,h)
    m=p-2*h
    ix=[(d,j) for d in range(1,m+1) for j in range(h+d,p-h+1)]
    T=fmpq_mat([[Q(comb(j-1,j-i)*comb(p-j+d,d-1-j+i),d)
                  if 0<=j-i<d else 0 for i in range(h+1,p-h+1)] for d,j in ix])
    G=(T.transpose()*T).inv()
    H=fmpq_mat(U)*G*fmpq_mat(U.transpose())
    N,D=H.numer_denom()
    _,R=N.lll(transform=True,rep='gram',gram='exact')
    Y=R*U
    best=None
    old=min(max(abs(int(x)) for x in r) for r in U.tolist()
            if int(sum(a*x for a,x in zip(A,r)))%p)
    for row in Y.tolist():
        a=sum(x*y for x,y in zip(A,row))
        assert a.q==1
        if not int(a)%p:
            continue
        assert not any(sum(x*y for x,y in zip(r,row)) for r in zip(*B))
        z=fmpq_mat([row])
        v=(z*G*T.transpose()).tolist()[0]
        y=dict(zip(ix,v))
        y.update({(1,j):y[1,j]-row[j-h-1] for j in range(h+1,p-h+1)})
        sol=dict.fromkeys(ix,0)
        for d,j in reversed(ix):
            if d==1:
                assert not y[d,j]
                sol[d,j]+=int(row[j-h-1])
                continue
            t=y[d,j]/d
            u=int((2*t.p+t.q)//(2*t.q))
            sol[d,j]+=d*u
            sol[d-1,j]-=(p-j+d)*u
            sol[d-1,j-1]-=(j-1)*u
            y[d-1,j]+=(p-j+d)*t
            y[d-1,j-1]+=(j-1)*t
        assert fmpq_mat([[sol[e] for e in ix]])*T==z
        k=max(map(abs,sol.values()))
        assert all(abs(sol[e]-x)<=2*p for e,x in zip(ix,v))
        if best is None or k<best[0]:
            best=k,int(a)%p
    print(p,round(log(old)/p,4),round(log(best[0])/p,4),best[1],flush=True)


if __name__=='__main__':
    for p in [47,61,79,101,127]:
        test(p)
