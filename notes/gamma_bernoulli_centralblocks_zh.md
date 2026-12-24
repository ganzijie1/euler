# 中心阶乘中分母的多段素数公式

沿用[中心阶乘](gamma_bernoulli_central_zh.md)和[修正因子](gamma_bernoulli_centralfactor_zh.md)。取 \(G(-n^2)=1,\ \deg G=d\)，系数公分母为 \(B\)，记 \(T_G=(PG-D)/(t+n^2)\)。令
\[
 \sqrt{2n}+1<q<2n,\quad q\text{ 为素数},\quad
 m=(q-1)/2,\quad j=\lfloor 2n/q\rfloor .
\]
若 \(q\nmid B,\ n+d<(j+1)m\)，则
\[
 v_q(a(G))=-j-1 .
\]

## 合并所有分母为 \(q\) 的矩

写 \(n=kq+r,\ 1\le r<q,\ \epsilon=(-1)^m\)。每个完整剩余系给 \(t(t^m-\epsilon)^2\)，而 \(j=2k+\mathbf1_{r>m}\)。模 \(q\) 有
\[
 P=(t^m-\epsilon)^j U(t),\quad
 U(t)=\begin{cases}
 t^k\prod_{i=0}^{r-1}(t+i^2)& r\le m,\\
 t^{k+1}\prod_{i=m+1}^{r-1}(t+i^2)& r>m .
 \end{cases}
\]
故 \(U(-n^2)\ne0,\ \deg(UG)<m\)。又 \(q\mid D\)，且 \(t+n^2\mid t^m-\epsilon\) 在有限域中成立。设
\[
 V=(UG)(t^m-\epsilon)/(t+n^2).
\]
则 \(\deg V<2m-1\)，且 \([t^{m-1}]V=U(-n^2)\)，可先将 \(UG\) 除以 \(t+n^2\) 验证。故对 \(1\le l\le j\)，
\[
 [t^{lm-1}]T_G=\binom{j-1}{l-1}(-\epsilon)^{j-l}U(-n^2)\pmod q .
\]

由 [DLMF 24.10.8](https://dlmf.nist.gov/24.10.E8) 以及 von Staudt–Clausen 定理，\(B_{2i}/(2i)\) 在 \(m\nmid i\) 时为 \(q\) 处整数。若 \(i=lm\)，则 \(l\le j<q\)，矩乘 \(q\) 后模 \(q\) 为 \(-\epsilon^l/l\)，因为 \(4^{lm}=1\bmod q\)。由二项式积分得
\[
 q\int T_G(t)\rho(t)\,dt\equiv
 (-1)^j\epsilon^j U(-n^2)/j\ne0\pmod q .
\]
再用 \(v_q(D)=j\)，调和项的分母至多含 \(q\) 一次，得出结论。

## 原始逼近的超指数分母

取 \(G=1\)。限制到 \(q>\sqrt n\log^2 n\)。若 \(n\ge(j+1)m\)，则 \(2n/(j+1)<q\le2n/(j+1)+1\)，每个 \(j\) 至多损失一个素数。总损失至多为 \(O(\log n\sum_{j\le2\sqrt n/\log^2 n}(j+1))=o(n)\)。由素数的 Mertens 估计，
\[
 \log\operatorname{den}(a_n)\ge \sum_{\sqrt n\log^2n<q<2n}(2n/q)\log q-o(n)
 \ge n\log n-O(n\log\log n).
\]
因此该族最简分母的对数至少为 \(n\log n\) 量级。[精确检验](verify_gamma_bernoulli_centralblocks.py)覆盖 \(n=8,16,\ldots,1024\) 的 601 个适用素数对。

## 非负低次因子的门槛

若 \(d=o(n)\)，固定 \(J\ge1\)，则 \(1\le j\le J\) 内不满足次数条件的素数总对数为 \(o(n)\)。只用每个素数至少两次的贡献，扣除 \(q\mid B\)，有
\[
 \log\operatorname{den}(a(G))\ge 2(2-2/(J+1))n-2\log B-o(n).
\]
故 \(G\ge0\) 于正半轴时，只要 \(\limsup n^{-1}\log B<2-\log2\)，即可由[正误差下界](gamma_bernoulli_centralfactor_zh.md)排除直接清分母。若还满足该文的二进稳定条件，门槛可提高到 \(2\)。当 \(\log B=o(n)\) 时保留 \(j+1\) 权重再令 \(J\) 任意大，得 \(\log\operatorname{den}(a(G))/n\to\infty\)。
