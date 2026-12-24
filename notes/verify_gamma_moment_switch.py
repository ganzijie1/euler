from verify_gamma_moment_projection import gram, Mat


def check(n):
    B=Mat([[1]+[0]*n,[-2]+[-1]*n])
    G=(B*gram(n).solve(B.transpose())).inv()
    x,y=Mat([[1],[0]]),Mat([[0],[1]])
    def dot(u,v):
        return (u.transpose()*G*v)[0,0]
    while True:
        if dot(y,y)<dot(x,x):
            x,y=y,x
        z=dot(x,x)
        q=dot(x,y)/z
        if 2*abs(q)<=1:
            break
        y=y-x*((2*q.p+q.q)//(2*q.q))
    assert abs(x[0,0]*y[1,0]-x[1,0]*y[0,0])==1
    assert dot(y,y)>=z and 2*abs(dot(x,y))<=z
    r=z*z/G.det()
    assert 3*r<=4
    print(n,x.entries(),round(int(r.p)/int(r.q),6),2*r>1)


if __name__=='__main__':
    for n in (1,2,3,4,6,8,12,16,20,24,32,40):
        check(n)
