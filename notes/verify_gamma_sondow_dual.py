from flint import fmpq_mat, fmpq, arb,ctx
from verify_gamma_sondow_cubic import rows


def weights(n):
    u=rows(n,0)[0][n:]
    H=[fmpq(0)]
    for i in range(1,4*n+1):
        H.append(H[-1]+fmpq(1,i))
    mat=[]
    vec=[]
    for t in range(3):
        d=[fmpq(0)]*(2*n+t+1)
        for i,x in enumerate(u):
            for j,y in enumerate(u):
                k=j+t
                if k!=i:
                    v=fmpq(x*y,k-i)
                    d[i]-=v
                    d[k]+=v
        w=[]
        a=0
        for v in d[:-1]:
            a+=v
            w.append(a)
        for h in range(n-t+1):
            mat.append([0]*h+w+[0]*(n-t-h))
            vec.append([sum(x*u[i-t]*H[n+h+i] for i,x in enumerate(u) if i>=t)])
    res=fmpq_mat(mat).solve(fmpq_mat(vec))
    return {n+1+i:row[0] for i,row in enumerate(res.tolist())}


if __name__=='__main__':
    ctx.prec=512
    for n in (2,4,6,8,10,12,16,20,24,32,40):
        d=weights(n)
        err=[float(arb(v)-arb(j).log()-arb.const_euler()) for j,v in d.items()]
        ratio=[d[2*i]-d[i] for i in range(n+1,2*n+1)]
        print(n,len(set(ratio)),max(map(abs,err)),err[0],err[-1],flush=True)
