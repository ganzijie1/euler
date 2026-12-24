from verify_gamma_bernoulli_oddrational import gram
from math import sqrt


def reduce_form(y,h,c):
    def norm(t):
        return h*t[0]**2+c*(t[1]-y*t[0])**2
    u,v=(1,0),(0,1)
    while True:
        if norm(u)>norm(v):
            u,v=v,u
        s=norm((u[0]+v[0],u[1]+v[1]))-norm(u)-norm(v)
        if abs(s)<=norm(u):
            break
        q=s/(2*norm(u))
        t=(2*int(q.p)+int(q.q))//(2*int(q.q))
        v=tuple(j-t*i for i,j in zip(u,v))
    assert abs(u[0]*v[1]-u[1]*v[0])==1
    assert h*c==norm(u)*norm(v)-s*s/4
    return u,v,float(norm(u))/sqrt(float(h*c))


if __name__=='__main__':
    for n in (27,39,51,63,75,87,99,111,123,147,171):
        u,v,R=reduce_form(*gram(n))
        print(n,u,v,round(R,6),flush=True)
