# 逆差分的严格交替逼近

令 \(Y=4\sinh^2(x/2)\)，\(g=(x/2)\coth(x/2)\)。取[正积分公式](gamma_bernoulli_laplace_zh.md)的逆级数
\[
 \frac1g=\sum_{k\ge0}(-1)^k a_kY^k,\qquad
 a_k=\frac{\int_0^1\prod_{j=1}^k((2j-1)^2-v^2)\,dv}{4^k(2k)!}.
\]
定义
\[
 U_k(n)=\frac{(2k-1)!}{\prod_{j=1}^k(n^2-j^2)},\qquad
 T_m(n)=f_n+\sum_{k=1}^m(-1)^{k+1}a_k U_k(n).
\]
若 \(n>m+1\)，则
\[
 0<(-1)^m(\gamma+\log n-T_m(n))<a_{m+1}U_{m+1}(n).
\]

## 正性与截断

令 \(u=x/2\)。有 \(1/g=\int_0^1\cosh(vu)/\cosh u\,dv\)。对 \(y=\sinh^2 u\)，被积函数满足
\[
 y(1+y)F''+(1/2+2y)F'+(1-v^2)F/4=0,\qquad F(0)=1.
\]
系数递推给上述积分。具体地，令 \(A=(1+v)/2,\ B=(1-v)/2\)。对 \(0<v<1\)，解为
\[
 F(y)=\frac{\int_0^1 t^{B-1}(1-t)^{1/2-B-1}(1+yt)^{-A}\,dt}
 {\mathrm B(B,1/2-B)} .
\]
按幂级数展开可验证，正轴由解析延拓得到。因 \((1+yt)^{-A}\) 的各阶导数交替，截断误差在整个正轴有严格交替符号。

将 \(1/g\) 的截断多项式记为 \(P_m\)。由 Beta 积分
\[
 \int_0^\infty e^{-nx}gY^k\,dx/x
 =\tfrac12\left[\mathrm B(n-k,2k)+\mathrm B(n-k+1,2k)\right]=U_k(n).
\]
故余项为 \(\int_0^\infty e^{-nx}(gP_m-1)\,dx/x\)。特别地当 \(n=2m\) 时，余项绝对值为 \(\exp(-(3\log3+o(1))m)\)。上界来自第一遗漏项，因 \(4^ka_k=e^{o(k)}\)，这从积分中限制 \(0<v<1/2\) 即得。下界用下两次截断之差，第二遗漏项与第一遗漏项的绝对值比趋于 \(1/3\)。这里 \(a_{k+1}/a_k\to1/4\) 由积分中增加的因子直接夹得。

## 消去对数

取 \(m=210^b\)，\(l=m-\lfloor\sqrt m\rfloor\)，\(S=\{2,3,5,7\}\)。置
\[
 R_b=(4b+2)T_m(2m)-\sum_{p\in S}(b+\mathbf1_{p=2})T_l(2pm).
\]
由 \(\log(2m)=\sum_{p\in S}(b+\mathbf1_{p=2})\log p\)，对数消失，质量为 1。每个较大节点的误差由第一遗漏项控制，指数至少为 \(5\log5-3\log3>3\log3\)，因为 \(2p\ge4\)。所以充分大时
\[
 0<\gamma-R_b=\exp(-(3\log3+o(1))m).
\]
