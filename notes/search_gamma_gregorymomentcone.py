from search_gamma_gregoryprimitivecone import primitive,basis,fmpz_poly,Symbol,Poly
def moments(F):
    n=F.degree()
    X=fmpz_poly([0,1])
    Y=0
    P=1
    for i in range(1,n+1):
        Y=Y*(X+i)+P*F[i]
        P*=X+i
    return Y
def run(n):
    T,Z,S,C=basis(n)
    rows=C.tolist()
    for j,vec in enumerate(rows):
        if not Z[j,0] or vec[-1]:continue
        f=primitive(vec)
        if not f[1]:continue
        sign=-1 if f[1]>0 else 1
        f*=sign
        g=moments(f)
        if g(1)<=0 or g[g.degree()]<=0:continue
        if min(g(fmpz_poly([1,1])))<0 and Poly.from_list([int(x) for x in g][::-1],gens=Symbol('t')).intervals(inf=1):continue
        print(n,j,int(Z[j,0])*sign,int(S[j,0])*sign,[sign*int(x) for x in vec],flush=True)
        return
if __name__=='__main__':
    for n in (32,40,50,60,72,80):run(n)
