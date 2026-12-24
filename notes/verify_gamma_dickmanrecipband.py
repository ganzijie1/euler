from flint import nmod_poly

def v(x):
    return (x & -x).bit_length()-1

def check(s,a,u):
    q=1<<(s+2)
    odd=[]
    common=[]
    for j in range(1,(1<<s)+2):
        b=v(j)
        w=j>>b
        if b>a:
            common.append(nmod_poly([1,-(2**(b-a)*w*pow(u,-1,q))**2%q],q))
        else:
            c=-(2**(a-b)*u*pow(w,-1,q))**2%q
            if b:
                common.append(nmod_poly([c,1],q))
            else:
                odd.append(c)
    def product(row):
        while len(row)>1:
            row=[row[k]*row[k+1] for k in range(0,len(row)-1,2)]+(row[-1:] if len(row)%2 else [])
        return row[0]
    p=product(common+[nmod_poly([c,1],q) for c in odd])
    results=set()
    for c in set(odd):
        coeff=(p//nmod_poly([c,1],q)).coeffs()
        r=sum(int(x)*pow(i>>v(i),-1,q)*(1<<(s-v(i))) for i,x in enumerate(coeff,1))%q
        results.add(r)
    print(s,a,u,results)
    assert len(results)==1 and v(results.pop())==s

for s,a in [(14,7),(15,8),(16,8),(16,9)]:
    for j in (1,13):
        check(s,a,2**(s-a)+j)
