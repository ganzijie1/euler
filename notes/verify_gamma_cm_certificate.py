from verify_gamma_cm_positive import tags,column,Matrix
from sympy import Rational as R

n=24
T=list(tags(n))
T.extend((4,r,i,8) for r in range(2,13) for i in range(-8,9))
T.extend((kind,r,i,23-r-i) for kind in (5,6) for r in range(1,24) for i in range(24-r))
bases=[
[1293,1003,918,934,1259,1029,1179,1304,947,1018,737,961,1036,755,901,754,1278,1260,1247],
[1260,1259,948,752,735,1278,1003,1300,947,992,886,934,932,1195,1247,1036,933,1017,1309]]
for basis,sign in zip(bases,[1,-1]):
    M=Matrix([column(n,*T[j]) for j in basis]).T
    v=Matrix([sign]+[0]*(M.rows-2))
    z=M[1:,:].inv()*v
    assert min(z)>=0 and M[1:,:]*z==v
    bound=-sign*(M[0,:]*z)[0]
    if sign==1:
        assert bound>R(14869,100000)
    else:
        assert bound<R(98190,100000)
    print(sign,bound.evalf(14)) 
joint=[
[973,934,1195,1018,1270,1237,1278,754,1305,1003],
[1270,1287,1018,973,1223,752,1210,1237,1305,983]]
for basis,sign in zip(joint,[1,-1]):
    M=Matrix([column(n,*T[j]) for j in basis]).T
    Rmat=M[1:2,:].col_join(2*M[2:11,:]+M[11:,:])
    v=Matrix([sign]+[0]*9)
    z=Rmat.inv()*v
    assert min(z)>=0 and Rmat*z==v
    bound=-sign*(M[0,:]*z)[0]
    if sign==1:
        assert bound>R(19426,100000)
    else:
        assert bound<R(93615,100000)
    print('combined',sign,bound.evalf(14))
