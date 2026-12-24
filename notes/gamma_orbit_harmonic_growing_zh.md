# 让基素数个数增长

沿用[多素数修正](gamma_orbit_harmonic_smooth_zh.md)，取前 \(r\) 个素数，令
\[
 r=\left\lfloor\frac{\log K}{20\log\log K}\right\rfloor,\qquad
 H=\lfloor K^{r/2}\rfloor .
\]
当 \(K\to\infty\) 时，在 \(K\le k_i\le2K\) 的指数向量中，比例趋于 1 的向量同时满足
\[
 \log v\le KH/10\quad\Longrightarrow\quad
 |\gamma-D(m)-u/v|\ge \exp(-K^{3/2}H).
\]
在此处允许的对数分母增长快于 \(\log m\) 的任何固定次幂。

## 参数核算

置 \(s=r+1,\ L=\prod p_i\)。由素数定理，\(\log L=(1+o(1))r\log r\)，故 \(\log m\asymp K\log K,\ L=K^{1/20+o(1)}\)。对 \(h(T),h(T/p_i)\) 使用[短行构造](gamma_orbit_harmonic_short_zh.md)，这次只取一次单项式及常数。令
\[
 B=1000(s+1)^3,\quad D_j=B^jH,\quad U=2B^{s+1}H+H+2.
\]
则 \(U=HK^{3/20+o(1)}\)。由[平移行列式](gamma_orbit_harmonic_casorati_zh.md)，与前 \(j-1\) 行正交的余子式列 \(R\) 给出
\[
 \operatorname{ord}(Q_j\widehat F R)
 \le 20(s+1)^2(2sD_{j-1}+L+1)-D_j
 < H+1-2sD_{j-1}.
\]
因此每行均增加秩。

所有用到的 Bernoulli 系数及公分母至多 \(\exp(O(U\log U))\)，常数绝对，因为 \(p_i<U\)，公分母由 \((U+2)!^2\) 清掉即可。每个约束矩阵有 \(sH\) 行，未知数至少 \(BH\)，故用统一边长 \(\lceil\exp(CU\log U)\rceil\) 的盒子足够。清分母后的行高度仍在同级别。于是行列式的对数高度
\[
 O(sU\log U)\le HK^{1/4}
\]
对充分大 \(K\) 成立。每个例外整数的对数至少为 \(K\)，故其数目至多 \(HK^{-3/4}\)，小于总数的 \(o(1)\)。

对其余点，有限展开的余项和各行取值满足
\[
 |Q_j(m)F_i(m)-P_{ji}(m)|\le m^{-H-1}\exp(O(U\log U)),\qquad
 |Q_j(m)|\le m^U\exp(O(U\log U)).
\]
这是因为单个 \(h(m/p_i)\) 的几何级数余项受下个矩控制。代入目标有理数后，清分母 \(2mv\) 以及 \(k_i\) 的系数只带来 \(\exp(KH/10+O(K\log K))\) 的因子，仍使余项小于 \(1/2\)。由 \(U\log m=o(K^{3/2}H)\) 得证。

这条下界在有理性问题中的限制仍是 \(\log\operatorname{den}(\gamma-D(m))\) 在有理假设下至少为 \((1/2-o(1))m\)，而 \(KH=m^{o(1)}\)。
