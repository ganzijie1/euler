# 一个调和数的长度和最优截断

对[指定比例的判据](gamma_harmonic_cone_zh.md)，只需计算一个 \(H_M\)，其中 \(M=\lceil (\log_2 n)/4\rceil\)。还需要有限个 Bernoulli 数和有理数幂。令
\[
 L_M(z)=2\sum_{j=0}^{3M-1}\frac{z^{2j+1}}{2j+1},\quad
 a=L_M(1/3),\quad l=\lfloor\log_2 M\rfloor,\quad z_M=\frac{M-2^l}{M+2^l}.
\]
取
\[
 g=H_M-\frac1{2M}+\sum_{j=1}^{3M-1}\frac{B_{2j}}{2jM^{2j}}-la-L_M(z_M).
\]
因为 \(0\le z_M\le1/3\)，两项对数截断误差都为 \(O(3^{-6M})\)。由[余项的积分表示](gamma_harmonic_reciprocal_short_zh.md)和 Stirling 公式，
\[
 |g-\gamma|\ll (1+l)3^{-6M}+\frac{(6M-1)!}{(2\pi M)^{6M}}
 \ll \exp(-6M(1+\log(\pi/3))).
\]
由于 \(6(1+\log(\pi/3))>4\sqrt5\log2\)，有 \(|a-\log2|+|g-\gamma|=o(n^{-\sqrt5})\)。因此对 \(1\le m\le n\) 及 \(j=1,2\)，在 \(na+mg^j\) 上的误差乘 \(n^{\sqrt5-1}\) 仍趋于零。原判据的两个方向和所取端点都保持。

## 只有一个 Euler–Maclaurin 截断时的下限

为区分截断本身和另行逼近对数的误差，先假设 \(\log M\) 精确给定。用 \(h_D(M)=H_M-1/(2M)+\sum_{j=1}^{D-1}B_{2j}/(2jM^{2j})\)。几何展开给出
\[
 |h_D(M)-\log M-\gamma|=
 2\int_0^\infty\frac{(t/M)^{2D}}{1+(t/M)^2}
 \frac{dt}{t(e^{2\pi t}-1)}.
\]
在 \(M\le t\le M+1\) 上，比例因子至少为 \(1/2\)，故对所有正整数 \(D\) 统一有下界 \(\gg e^{-2\pi M}/M\)。取 \(D\) 最接近 \(\pi M\)，首个舍弃项给出上界 \(\ll e^{-2\pi M}/\sqrt M\)。从而想让单个截断本身达到 \(o(n^{-\sqrt5})\)，必须
\[
 M\ge\left(\frac{\sqrt5\log2}{2\pi}-o(1)\right)\log_2 n.
\]
系数约 \(0.2467\)。该限制只对单个调和数的这种截断成立，不限制多项组合及其他算法。

[有理数比对](verify_gamma_harmonic_quarter.py)对 \(d=\lceil\log_2 n\rceil\) 从 4 至 80 以及 \(100,128,256,512,1024,1312\) 分别计算两种有理截断。83 组中，除 \(d=4\) 外，两种公式在两个坐标上的最大差均小于 \(2^{-9d/4}\)。在 \(d=4\) 时差约为 \(0.002216\)，超过该单位常数门槛的 \(0.001953\)。所有样本的差均小于 \(2\cdot 2^{-9d/4}\)。前文渐近证明只要求充分大的下标，且比较的是与真实常数的距离。
