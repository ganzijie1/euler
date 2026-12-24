from flint import fmpq
from sympy import primerange


def val2(a):
    a=abs(int(a))
    return (a & -a).bit_length()-1


def check():
    h=[fmpq(0)]
    for i in range(1,2**15+1):
        h.append(h[-1]+fmpq(1,i))
    def g(i):
        return h[i]-fmpq(1,2*i)
    tests=0
    for k in range(6,11):
        n=2**k
        for i in range(4):
            m=n<<i
            t=(1-(k+i+1)*g(m)+(k+i)*g(2*m))/(g(m)-2*g(2*m)+g(4*m))
            A=-m**4*(64+48*(k+i)+36*t)
            assert A>0
            assert val2(A.p)-val2(A.q)==4*(k+i)+3+val2(10+3*(k+i))
            for s in range(2):
                a,b,c=[h[2**(s+i+j)//2] for j in range(3)]
                u=((k+i)*(b-a)-a)/(a-2*b+c)
                z=-64-48*(k+i)-36*u
                assert (z>0)==(s+i==0)
                for p in primerange(2*n*32//(32*2**s+1)+1,2*n//2**s):
                    if (a-2*b+c).p%p and p*p>4*m:
                        diff=A-m**4*z
                        assert diff.q%p and diff.p%p==0
                        tests+=1
    print(tests,'local residues verified')


if __name__=='__main__':
    check()
