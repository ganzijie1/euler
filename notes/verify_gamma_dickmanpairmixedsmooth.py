from verify_gamma_dickmanpairmixedgrid import solve, Q, factorial, dot

def smooth(changes,a,M):
    s=a+1
    D=M-1
    def f(d):
        return d*d-d-1
    g=[Q(f(d),factorial(d+1)) for d in range(M+1)]
    h=[Q(0)]*(M+1)
    h[s+1]=Q(1,(s+2)*f(s))
    for d in range(s,D-1):
        h[d+2]=((d+1)*h[d+1]-h[d])/(d+3)
        assert g[d]-(d+1)*g[d+1]+(d+3)*g[d+2]==0
        assert g[d+1]*h[d+2]-g[d+2]*h[d+1]==Q(1,factorial(d+3))
    u=changes.copy()
    k=round(dot(h,u))
    u[s]+=k*f(s+1)
    u[s+1]-=k*(s+2)*f(s)
    phi=[max(0,(j-2*a)*(3*a-j))**3 for j in range(M+1)]
    c=dot(h,u)/dot(h,phi)
    y=[c*t for t in phi]
    y[s]=(dot(g,u)-dot(g,y))/g[s]
    rem=[i-j for i,j in zip(u,y)]
    for d in range(s,D-1):
        t=rem[d]
        for i,k in enumerate((1,-d-1,d+3)):
            rem[d+i]-=k*t
            u[d+i]-=k*round(t)
    assert not any(rem)
    assert dot(g,u)==dot(g,changes)
    return u

if __name__=='__main__':
    for a in [3,4,6,8,12,16]:
        solve(a,smooth)
