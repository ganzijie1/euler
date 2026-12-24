"""Exact real-column optima with integer outputs and nonzero residue."""
from flint import arb, ctx
from verify_gamma_bt_projection import projected_data, indices


def costs(p,g,data):
    R,t,S = data
    def inner(x,y):
        u,v=x
        w,z=y
        return g*g*u*w/R+(v-g*u*t)*(z-g*w*t)/S
    x,y=(1,0),(0,1)
    while True:
        if inner(x,x)>inner(y,y):
            x,y=y,x
        r=inner(x,y)/inner(x,x)
        if abs(2*r)<=1:
            break
        k=(2*int(r.p)+int(r.q))//(2*int(r.q))
        y=(y[0]-k*x[0],y[1]-k*x[1])
    assert abs(x[0]*y[1]-x[1]*y[0])==1
    z=x if x[1]%p else y
    assert z[1]%p
    return inner(x,x),inner(y,y),inner(z,z),z[1]%p


if __name__=="__main__":
    ctx.prec=192
    for p,g in indices.items():
        data=projected_data(p)
        for scale in (p,g):
            a,b,c,r=costs(p,scale,data)
            def rate(x):
                return (arb(x).log()/(2*(p-1))).str(8)
            print(p,"free" if scale==p else "image",rate(a),rate(b),rate(c),r,flush=True)
