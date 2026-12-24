from gamma_gregory_precondition import basis
from flint import fmpz_poly,fmpq,fmpq_series,fmpq_mat,ctx,arb
from math import comb

def run(n):
    T,Z,S,C=basis(n)
    ctx.cap=2*n+2
    ctx.prec=5*n
    A=fmpq_series([fmpq(1,j+1) for j in range(ctx.cap)])
    B=1/A
    mu=[fmpq(1,2)]
    for j in range(2*n):mu.append(mu[-1]+B[j+2])
    x=fmpz_poly([0,1])
    rows=[]
    for i,c in enumerate(C.tolist()):
        if c[0] or c[-1]:continue
        z=[(-1)**j*sum(int(a)*comb(k,j) for k,a in enumerate(c)) for j in range(n)]
        u=fmpq_series(z)/A
        e=sum(u[j] for j in range(n))/n
        h=fmpz_poly(z[:-1][::-1])
        k,b=divmod(h*x,1-x)
        assert not b
        bound=fmpq(2*sum(map(abs,T.tolist()[i]))-abs(T[i,0]),4**n)
        rows.append((bound,e,k,i))
    rows.sort(key=lambda t: t[0])
    def inner(f,g):return sum(a*mu[i] for i,a in enumerate(f*g))
    best=0
    K=[]
    E=[]
    found=False
    for d,(bound,e,k,i) in enumerate(rows,1):
        K.append(k)
        E.append(e)
        best=max(best,2*(n*(n+1)*e)**2/inner(k,k))
        if not any(Z[t[3],0] for t in rows[:d]):continue
        M=fmpq_mat([[inner(f,g) for g in K] for f in K])
        v=fmpq_mat([[a] for a in E])
        val=2*(n*(n+1))**2*(v.transpose()*M.solve(v))[0,0]
        assert val>=best
        if val>1:
            print(n,d,float(arb(bound)),float(arb(best)),float(arb(val)),flush=True)
            found=True
            break
    assert found
if __name__=='__main__':
    for n in (30,40,50,60,72,80):run(n)
