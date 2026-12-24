# 一般整数权重的绝对积分主项

设 \(M\sim\eta d\log d,\ \eta>0\)，非零整数权重满足
\[
 \sum_{j\le M} w_j j^{-2r}=0\quad(1\le r\le d),\qquad
 \log\|w\|_\infty\le2d\log M+o(M).
\]
按[前文](gamma_quantum_bessel_dense_norm_zh.md)定义 Binet 核和绝对积分。则仍有
\[
 \log\|K\|_*=2d\log M+o(M).
\]
这里不再要求 \(c_j=w_j/j^{2d}\) 为整数。证明分为以下几步。

## 各分母的对数总和

记 \(v_j=\operatorname{den}(c_j)\)。对 \(p>M/d\)，由[分离多项式](gamma_quantum_bessel_dense_zh.md)有 \(v_p(v_j)\le4M/p\) 且只有 \(p\mid j\) 才有贡献。小素数使用 \(v_p(v_j)\le2d v_p(j)\)。于是
\[
 \sum_{j\le M}\log v_j
 \le 2dM\sum_{p\le M/d}\frac{\log p}{p-1}
 +4M^2\sum_{p>M/d}\frac{\log p}{p^2}
 =o(M^2).
\]
此外，支撑至少有 \(d+1\) 项。由前文选取小素因子部分的估计，在支撑中存在某个 \(j\) 满足 \(\log|w_j|\ge2d\log M-o(M)\)，所以 \(|c_j|\ge e^{-o(M)}\)。

置 \(x_j=(j/M)^2,\ F(z)=\sum c_j/(z-x_j)\)。足以证明对任意固定非退化闭区间 \(I\subset(-\infty,0)\)，\(\int_I|F|\ge e^{-o(M)}\)。若不成立则沿子列至多为 \(e^{-\delta M}\)。继续取子列，使支撑大小 \(s\) 满足 \(s/M\) 有极限。

## 稀疏支撑

若 \(s=o(M)\)，乘上支撑点的线性因子之积，得到次数小于 \(s\) 的多项式 \(P\)，在 \(I\) 上的绝对积分至多为 \(e^{-\delta M+o(M)}\)。由 Markov 不等式控制最大值，再用 Chebyshev 外推到 \([0,1]\)，损失至多为 \(\exp(O_I(s+\log(s+1)))\)。而在前述选定的 \(j\) 处，
\[
 |P(x_j)|=|c_j|\prod_{l\ne j,\ c_l\ne0}|x_j-x_l|
 \ge |c_j|\,M^{-2(s-1)}\big((s-1)!/2^{s-1}\big)^2.
\]
这是因为 \(|j^2-l^2|\ge|j-l|^2\)，每个正距离至多重复两次。右端至少为 \(\exp(-o(M))\)，矛盾。

## 密集支撑的清分母多项式

若 \(s/M\) 有正极限，取 \(l=o(M)\) 且 \(l\to\infty\)，使 \(\sum\log v_j=o(Ml)\)。用[前文的整值偶多项式](gamma_quantum_bessel_dense_norm_zh.md) \(P_r\) 取
\[
 Q(z)=\sum_{r=0}^l b_r P_r(M\sqrt z).
\]
可使 \(b_r\) 为不全零的整数，\(\log\max|b_r|=o(M)\)，且 \(Q(x_j)\equiv0\bmod v_j\) 对每个 \(j\) 成立。取边长为 \(2+\lceil(\prod v_j)^{1/(l+1)}\rceil\) 的整数盒，按所有余数分组再取差即可。由阶乘估计，\(Q\) 在每个固定紧集上的上界为 \(e^{o(M)}\)。

为了去掉靠近原点的少数大系数而将增长损失控制在 \(o(M)\)，取
\[
 J=\lfloor M/(\log M)^2\rfloor,\qquad
 B(z)=Q(z)\prod_{j=1}^J(M^2 z-j^2).
\]
于是 \(\deg B=o(M)\)，在固定紧集上 \(|B|\le e^{o(M)}\)。各 \(b'_j=c_j B(x_j)\) 都为整数，且不全为零，因为支撑大小大于次数。对 \(j>J\)，由权重上界 \(\log^+|c_j|\le 2d\log(M/J)+o(M)=o(M)\)，故 \(\max|b'_j|\le e^{o(M)}\)。

## 多项式部分的处理

分解
\[
 B(z)F(z)=\sum_j\frac{b'_j}{z-x_j}+P(z),\qquad \deg P<\deg B .
\]
左侧在 \(I\) 上的绝对积分指数小，极点和在该处至多次指数增长，所以 \(P\) 在 \(I\) 上的绝对积分至多 \(e^{o(M)}\)。按稀疏情形的多项式外推，\(P\) 在任意固定紧集上至多 \(e^{o(M)}\)，复紧集可直接展开为 Chebyshev 级数。故 \(BF\) 在割线外的每个固定紧集上至多次指数增长。

现在原样使用前文的两常数定理、圆周积分及 Jensen 论证。所有圆周积分中多项式部分没有贡献，因此得到非零整系数向量 \(b'_j\) 的矛盾。最后对 \(t\in[\alpha M,2\alpha M]\) 取 \(I=[-4\alpha^2,-\alpha^2]\)，再令 \(\alpha\downarrow0\)，得到绝对积分的对数主项。
