"""Rational witnesses for nonexistence of a bounded representation."""
from verify_gamma_quantum_path import generate, near, Mat
from math import gcd


def test(blocks, N, K):
    R=Mat(3,3)
    T=blocks[N][5]
    plane=Mat(0,2)
    for i in range(N,K+1):
        H=blocks[i][2]
        R+=i**10*(H*H.transpose())
        if i>=3*N:
            continue
        rows=[[H[0,j]+T*H[1,j],H[2,j]] for j in range(3)]
        if not plane.nrows() or any(v.q!=1 for v in (Mat(rows)*plane.inv()).entries()):
            plane=Mat(plane.tolist()+rows).hnf()
            plane=Mat(plane.tolist()[:2])
    # Lift the two integral dual generators, and project off the middle coordinate.
    a,b,c,d=plane.entries()
    for i in range(3*N,K+1):
        H=blocks[i][2]
        rows=[[H[0,j]+T*H[1,j],H[2,j]] for j in range(3)]
        assert all(v.q==1 for v in (Mat(rows)*plane.inv()).entries())
    den=(a*d-b*c)*R[1,1]
    def lift(x,z):
        return Mat([[x*R[1,1],-R[1,0]*x-R[1,2]*z,z*R[1,1]]])
    u,v=lift(d,-c),lift(-b,a)
    def dot(x,y):
        return (x*R*y.transpose())[0,0]
    while True:
        if dot(u,u)>dot(v,v):
            u,v=v,u
        if 2*abs(dot(u,v))<=dot(u,u):
            break
        v-=u*near(dot(u,v),dot(u,u))
    for row in [u,v]:
        w=(row[0,1]-T*row[0,0])%den
        w=min(w,den-w)
        if not w:
            continue
        err=0
        for i in range(N,K+1):
            H=blocks[i][2]
            for j in range(3):
                r=(w*H[1,j])%den
                err+=i**5*min(r,den-r)
        if w>1000*err:
            g=gcd(w,den)
            recovered=[]
            for i in range(N,K+1):
                H=blocks[i][2]
                z=Mat([[int((2*w*H[1,j]+den)//(2*den)) for j in range(3)]])
                recovered.append((z*H.inv()).entries())
            assert all(a==recovered[0] for a in recovered)
            a,b,c=recovered[0]
            if a:
                print('recovered rational',c/a,flush=True)
            print('excluded',N,K,'ratio bits',w.bit_length()-err.bit_length(),'witness bits',(den//g).bit_length(),flush=True)
            return True
    print('inconclusive',N,K,flush=True)
    return False


if __name__=='__main__':
    blocks={u[0]:u for u in generate(450)}
    for n,k in [(16,100),(20,260),(24,450)]:
        assert test(blocks,n,k)
