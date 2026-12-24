from verify_gamma_dickmanpairmixedmoment import matrix,Mat
from math import prod
def check(scales,N):
    old=1
    prev=[]
    for n in range(N+1):
        rows=sum([matrix(n,m) for m in scales],[])
        S=Mat(rows).snf()
        factors=[abs(int(S[i,i])) for i in range(n+1)]
        assert factors[:-1]==prev
        prev=factors
        H=Mat(rows).hnf()
        new=abs(int(prod(H[i,i] for i in range(n+1))))
        assert new==old*factors[-1]
        old=new
    print(scales,N+1,factors[-1])
if __name__=='__main__':
    for scales in [(1,2),(2,3),(3,4),(1,2,3),(2,4,5),(1,2,3,4),(3,5,7,11)]:
        check(scales,16)
