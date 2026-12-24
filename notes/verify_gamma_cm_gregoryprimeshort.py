from verify_gamma_cm_gregorysmall import basis
from flint import arb,ctx


def run(p):
    F,Z,S,C=basis(p,False)
    rows=[]
    for i,row in enumerate(F.tolist()):
        l=int(Z[i,0])
        s=int(S[i,0])
        assert l%p==0 and (s-l//p)%p==0
        if l%(p*p)==0:
            continue
        bound=int(2*sum(map(abs,row))-abs(row[0]))
        rows.append((bound,l,s,i))
    bound,l,s,i=min(rows)
    ctx.prec=8*p+80
    print(p,len(rows),bound/4**p,l,s,(arb.const_euler()*l+s).str(6),flush=True)


if __name__=='__main__':
    for p in (31,41,53,61,71,83,97,101,109,127):
        run(p)
