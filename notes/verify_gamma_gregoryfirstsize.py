from verify_gamma_cm_gregoryterminal import data
from sympy import primerange,factorint
from math import prod
def maxima(p,q):
    n=p-1
    j=1
    scores={}
    t=q
    while t<=n:
        i=n-n%t
        scores[i]=i+j*(q-1)
        t*=q
        j+=1
    return [i for i,s in scores.items() if s==max(scores.values())]
def check(p):
    D=data(p)[2][0]
    assert D%p==0 and (D//p)%p
    B=D//p
    facts=factorint(B)
    ties=0
    for q in primerange(2,p):
        I=maxima(p,q)
        if len(I)==1:
            assert facts.get(q,0)==int(I[0]%(q-1)==0),(p,q,I,facts)
        else:
            ties+=1
            assert any(i%q**(q+1)==0 for i in I)
    return B,ties,max(facts.values(),default=0)
if __name__=='__main__':
    rows=[(p,*check(p)) for p in primerange(5,510)]
    print(len(rows),sum(t for p,B,t,v in rows),sum(v>1 for p,B,t,v in rows))
    print([(p,B) for p,B,t,v in rows if v>1][:10])
    print([(p,B) for p,B,t,v in rows if p%16==15])
