# 尺度数增长时的正误差与分母

取整数 \(k\ge0,m\ge1\)，在尺度 \(n_j=3^{k+j},\ 0\le j\le m\) 上定义
\[
 T(y)=\prod_{i=1}^{m-1}\frac{y-9^{-i}}{1-9^{-i}},\quad
 A=k+\tfrac32+T'(1),\qquad
 \sum_{j=0}^m b_jy^j=T(y)(1+A-Ay).
\]
置 \(Q_{k,m}=\tfrac32\sum b_jD(n_j)\)。当 \(m=1\) 时即为[双尺度构造](gamma_quantum_bessel_newton_two_zh.md)。它满足
\[
 \log(Q_{k,m}-\gamma)=-[2mk+m(m-1)]\log3+
 O(m\log(m+1)+\log(k+2)),
\]
且当 \(k+m\to\infty\) 时
\[
 \log\operatorname{den}(Q_{k,m})\ge(2-o(1))3^{k+m}.
\]

## 正积分

由 Binet 公式，写
\[
 D(n)=\tfrac23(\log n+\gamma)+\log3+
 \int_0^\infty\frac{\omega(t)}{n^2+t^2}\,dt,\qquad
 \omega(t)=2t\left(\frac1{3(e^{2\pi t}-1)}-\frac1{e^{6\pi t}-1}\right)>0.
\]
权系数满足 \(\sum b_j=1,\ \sum jb_j=-k-3/2\)，使对数项消去。记 \(x_j=n_j^{-2}\)。\(T\) 的系数给出在 \(x_0,\ldots,x_{m-1}\) 取样后插值到 0 的权重，因为其零点正好消去 \(x,\ldots,x^{m-1}\)。对 \(x/(1+t^2x)\) 的插值结果为
\[
 K_0(t)=\frac{t^{2m-2}}{\prod_{j=0}^{m-1}(n_j^2+t^2)}.
\]
该式由通分或插值余项直接得到。平移一档得到 \(K_1\)，其与 \(K_0\) 的比为 \((n_0^2+t^2)/(n_m^2+t^2)<1\)。故 \(Q_{k,m}-\gamma\) 等于
\[
 \tfrac32\int_0^\infty \omega(t)\big((1+A)K_0(t)-A K_1(t)\big)\,dt>0.
\]
下界只取 \(1\le t\le2\)，用 \(\prod_{j=0}^{m-1}(1+4/n_j^2)\le\exp(4\sum_{j\ge0}9^{-j})\)。上界用 \(K_0\le t^{2m-2}\prod n_j^{-2}\) 和 \(\omega(t)=O((1+t)e^{-2\pi t})\)。因 \(A=O(k+m)\)，得到误差公式。

## 最大尺度保留下来的素数

令 \(M=3^{k+m}\)。权系数可用 \(2\prod_{i=1}^{m-1}(9^i-1)^2\) 清分母。清分母后的整数最大绝对值对数为 \(O(m^2+\log(k+2))\)，且末项非零。故排除分母与末项分子的素因子，总损失的对数权重为 \(o(M)\)。

其余 \(M<p<3M\) 的素数只出现在 \(D(M)\) 内。模 \(p\) 有 \(pD(M)\) 等于 1 或 \(3/2\)，因为只有 \(p,2p\) 可能出现。因此这些素数全部保留。由素数定理得分母下界。因误差对数的绝对值只有 \(O((k+m)^2)\)，即使允许 \(m\) 无界也不能使约分分母乘误差趋零。
