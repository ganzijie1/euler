# 三次连续跳变给出的支集下界

在[最近格点](gamma_laguerre_support_zh.md)的记号中，若 \(x\) 无理，则
\[
 \limsup_{N\ {\rm odd}}\frac{s_N\log N}N
 =\limsup_{N\ {\rm odd}}\frac{\log d_N}N
 \ge\frac{\rho}{1+\rho}=0.56984029\ldots,
 \qquad \rho^3=\rho+1,\quad \rho>1 .
\]
此处 \(d_N=\operatorname{den}(r_N)\)。该推导适用于任意无理数，仍需在 \(\gamma\) 上独立验证一个无界性条件。

## 三次跳变

令 \(a<b<c\) 为连续三次跳变下标。定义 \(M_i=L_i/d_i,\ A_i=L_i r_i\)。由最近整数性质有
\[
 A_b=(L_b/L_a) A_a+u,\qquad
 A_c=(L_c/L_b) A_b+v,\qquad
 0<|u|\le b^2,\quad 0<|v|\le c^2.
\]
这是因为 \(r_a=r_{b-2}\)，而 \(L_b/L_{b-2}\le b(b-1)\)，第二式同理。又 \(M_i\mid A_i\)，故
\[
 (M_a,M_b)\mid u,\quad (M_b,M_c)\mid v,\quad
 (M_a,M_c)\mid (L_c/L_b)u+v .
\]
最后的整数非零，因为最近值在嵌套格上离开某点之后不可能返回。另有 \((M_c,L_c/L_b)\mid v\)，从而 \(M_c/(M_c,L_b)\mid v\)，这里用 \(M_c\mid L_c\)。

对三个正整数，其乘积整除最小公倍数乘三个两两最大公因数，这可逐素数比较。因 \(M_a,M_b\mid L_b\)，最小公倍数至多 \(L_b c^2\)。合并得
\[
 M_a M_b M_c\le 2c^8 L_c,\qquad
 d_a d_b d_c\ge L_aL_b/(2c^8).
\]
两个连续跳变另有 \(d_a d_b\ge L_{b-2}\)。

## 增长率

反设对足够大的下标 \(\log d_i\le Ci\)，其中 \(1/2<C<\rho/(1+\rho)\)。令 \(R=C/(1-C)\)。两点界与素数定理给出 \(b/a,\ c/b\le R+o(1)\)。三点界给出
\[
 a+b\le (R+o(1))c .
\]
所以 \(R^{-2}+R^{-1}\le R\)，与 \(R<\rho\) 矛盾。
