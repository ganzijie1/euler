from sympy import primitive_root, divisors


def check(p, h):
    mod = p**h
    def log(x):
        z = (pow(x,p-1,mod)-1)%mod
        v = 0
        for j in range(1,2*h+1):
            a = j
            while a%p == 0:
                a //= p
            v += (-1)**(j-1)*(z**j//(j//a))*pow(a,-1,mod)
        return v*pow(p-1,-1,mod)%mod
    prefix=[0]
    for a in range(1,mod):
        prefix.append((prefix[-1]+(pow(a,-1,mod) if a%p else 0))%mod)
    def T(a):
        return -prefix[(a-1)%mod]
    count=0
    for n in divisors(p-1):
        root = pow(int(primitive_root(p)),(p-1)*p**(h-1)//n,mod)
        roots = [pow(root,j,mod) for j in range(1,n)]
        for k in range(1,n+1):
            x=k*pow(n,-1,mod)%mod
            dp=(log(n)-sum(pow(z,-k,mod)*log(1-z) for z in roots))%mod
            assert ((p-1)*dp-p*T(x))%mod==0
            digit=0
            a=k
            for j in range(1,h):
                a=((a*p-1)%n)+1
                digit -= p**j*T(a*pow(n,-1,mod))
            assert (dp-digit)%mod==0
            assert (dp-p*prefix[(k*p-1)//n])%(p*p)==0
            count+=1
    return count


if __name__=='__main__':
    print(sum(check(p,h) for p,h in [(3,7),(5,6),(7,5),(11,4),(13,4),(17,4),(31,3),(61,3)]))
