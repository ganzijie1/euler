# 有理系数修正多项式与整数 Chebyshev 常数

设 \(B\asymp d\log d\)，\(d\) 沿偶数趋于无穷。对所有[允许的非零多项式](gamma_bt_binetrelax_zh.md)
\[
 Q=\sum_{i=1}^B c_ix^i,\qquad i^dc_i\in\mathbb Z,\qquad
 (1-x)^{d+1}\mid Q,
\]
有
\[
 \lim_{d\to\infty}\left(\inf_Q\int_0^1|Q(x)|\,dx/x\right)^{1/B}
 =t_{\mathbb Z}([0,1]).
\]
这里 \(t_{\mathbb Z}\) 为非零整系数多项式在单位区间的最小一致范数的次数方根极限。结论同样适用于一致范数。此处不另加指定首项或素数剩余类条件。

## 去掉大分母所在的下标

写 \(L=\log B,\ X=L/\log L,\ Y=L\log L\)。列出例外集合 \(E\)，包括所有被 \(X<p\le Y\) 中某个素数整除的下标，以及被 \(p\le X\) 的某个 \(p^a>X\) 整除的下标。其大小 \(k=o(B)\)。第一部分的比例由素数计数上界及分部求和至多为 \(O((1+\log(Y/X))/\log X)\)。第二部分对 \(p\le\sqrt X\) 每个素数只要计算第一个超过 \(X\) 的幂，对 \(p>\sqrt X\) 求和 \(1/p^2\)，合计 \(O(X^{-1/2})\)。

令 \(\theta=x\,d/dx,\ J=\lceil 2B/Y\rceil,\ A=\operatorname{lcm}(1,\ldots,\lfloor X\rfloor)^d\)。则
\[
 F=A\theta^J Q,\qquad [x^i]F\in\mathbb Z\quad(i\notin E).
\]
小素数由 \(A\) 消去。对 \(p>Y\)，由[倍数下标测试](gamma_bt_binetrelaxnorm_zh.md)，每个分母的 \(p\) 指数至多 \(2B/p\)，且仅在 \(p\mid i\) 出现。又 \(\log A=O(dX)=o(B)\)，由 Markov 不等式
\(\|F\|_\infty\le A(2B^2)^J\|Q\|_\infty=e^{o(B)}\|Q\|_\infty\)。

## 用低阶算子消掉例外

取 \(m=2k+1=o(B)\)。存在非零多项式
\[
 P(z)=\sum_{j=0}^m a_j\binom zj,\qquad a_j\in\mathbb Z,\quad
 \log\max|a_j|=o(B),\quad P(E)=0 .
\]
事实上 \(U=\sum_{j\le m}\binom Bj=e^{o(B)}\)。让各整数系数在 0 与 \(4U\) 之间变化，则 \((4U+1)^{m+1}>(4U^2+1)^k\)，两组取值相同的系数相减即可。

若 \(Q\) 的非零项多于 \(m\)，则 \(P(\theta)F\) 是非零整系数多项式。为控制算子范数，用
\(\binom\theta j=x^j(d/dx)^j/j!\)。
将 \(F\) 展开成 \(T_l(2x-1)\)，各系数绝对值至多 \(2\|F\|_\infty\)。由 \(T_l'=l U_{l-1}\) 及 \(U_{l-1}\) 的余弦和展开，各阶导数的最大绝对值在 1 处达到。由 Chebyshev 微分方程在端点递推得
\[
 \frac{2^j T_l^{(j)}(1)}{j!}
 =4^j\frac l{l+j}\binom{l+j}{2j}\qquad(1\le j\le l).
\]
故 \(j\le m\) 时算子范数至多为 \(2(B+1)4^m\max_{j\le m}\binom{B+j}{2j}=e^{o(B)}\)。于是
\[
 t_{\mathbb Z}^{B}\le\|P(\theta)F\|_\infty\le e^{o(B)}\|Q\|_\infty .
\]

## 稀疏情形和上界

若只有 \(o(B)\) 项，由[首个非例外系数证明](gamma_bt_binetrelaxnorm_zh.md)中的另一组例外集合，可找到一个非零 \(c_r\) 满足 \(|c_r|\ge e^{-o(B)}\)。此时 Cauchy 行列式公式的两侧乘积各至多为 \((2B+1)^l/l!\)，其中 \(l=o(B)\)，故 \(\|Q\|_\infty\ge e^{-o(B)}\)。这处理了算子可能将整个多项式消掉的情形。

将任一最优的 \(B-d-2\) 次以内整系数多项式乘 \(x(1-x)^{d+1}\)，得到允许的多项式，积分至多是原一致范数。反向用 Markov 不等式损失至多多项式因子即可从一致范数转到积分。最小一致范数的次数方根极限由乘法次可乘性得到。

## 对原修正法的含义

采用 [Giraudin 的预印本所报界](https://arxiv.org/abs/2610.00386) \(0.4222286000\le t_{\mathbb Z}\le0.4226846976\)，仅用
\(d!(2\pi)^{-d-1}\int_0^1|Q|\,dx/x\)
压到零的次数临界常数为 \(1/(-\log t_{\mathbb Z})\)。有理放宽在此指数上没有收益。实际振荡积分中的抵消仍可能产生更小的误差。
