from verify_gamma_bernoulli_oddrational import gram
from verify_gamma_bernoulli_oddbinary import reduce_form
from math import isqrt,lcm


def floor_root(x):
    return isqrt(int(x.p)//int(x.q))


def check(n):
    G=gram(n,third=True)
    c=G[1,1]
    x,y=-G[0,1]/c,-G[1,2]/c
    A,B,C=G[0,0]-c*x*x,G[0,2]-c*x*y,G[2,2]-c*y*y
    D=A*C-B*B
    assert D>0 and c>0 and A>0
    def norm(s,a,t):
        return A*s*s+2*B*s*t+C*t*t+c*(a-x*s-y*t)**2
    u,_,_=reduce_form(x,A,c)
    cap=norm(*u,0)
    scale=lcm(*(int(v.q) for v in (A,B,C,cap)))
    limit=floor_root(cap*A/D)
    smax=floor_root(cap*C/D)
    A,B,C,cap=(int(v*scale) for v in (A,B,C,cap))
    den=lcm(int(x.q),int(y.q))
    X,Y=int(x*den),int(y*den)
    mul,num=int(c.q)*den**2,int(c.p)*scale
    cap*=mul
    best=cap
    answers=set()
    # A s^2+2B s t+C t^2 >= D s^2/C, also >= D t^2/A.
    for s in range(smax+1):
        if (A*C-B*B)*s*s*mul>best*C:
            break
        radius=isqrt(best*C//mul-(A*C-B*B)*s*s)
        for t in range(max(-limit,(-B*s-radius)//C),min(limit,(-B*s+radius)//C)+1):
            if not s and t<=0:
                continue
            base=(A*s*s+2*B*s*t+C*t*t)*mul
            if base>best:
                continue
            r=X*s+Y*t
            m=r//den
            for a in (m,m+1):
                Q=base+num*(a*den-r)**2
                if Q<=best:
                    if Q<best:
                        answers.clear()
                    best=Q
                    answers.add((s,a,t))
    assert answers and cap<num*den**2
    assert (best==cap)==any(t==0 for s,a,t in answers)
    print(n,sorted(answers),float(best/cap),flush=True)


if __name__=='__main__':
    for n in (27,39,51,63,75,87,99,111,123,147):
        check(n)
