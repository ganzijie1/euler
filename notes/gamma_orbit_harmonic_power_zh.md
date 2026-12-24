# 对数分母超过对数的固定次幂

取前 \(r\) 个素数 \(p_i\)，\(r\to\infty\)，置
\[
 K=\lceil r^3(\log r)^2\rceil,\quad H=K^{\lfloor r/2\rfloor},\quad
 m=\prod_{i=1}^r p_i^{k_i},\qquad K\le k_i\le2K .
\]
记 \(D(m)=H_m-\sum_i k_i(H_m-H_{m/p_i})\)。除去比例趋于零的指数向量后，每个分母 \(v\) 满足 \(\log v\le H\) 的有理数 \(u/v\) 均有
\[
 |\gamma-D(m)-u/v|\ge e^{-H^2}.
\]
这里 \(\log H\asymp(\log m\log\log m)^{1/4}\)。

## 同时逼近

取 \(s=r+1,\ q_1=1,\ q_{i+1}=p_i,\ S=\sum q_i\)，并令 \(D=100S(s+1)H\)。有 \(S=O(r^2\log r)\) 及
\[
 \log D=O(r\log r),\qquad
 D\log D=O(Hr^4(\log r)^2)=o(H\log m).
\]
按[低余维引理](gamma_orbit_harmonic_codim_zh.md)构造短行，使用[伸缩消失阶界](gamma_orbit_harmonic_laplace_zh.md)给出的 \(Z(t)=7S(t+1)\)。余维至多 \(2sH\)，且 \(Z(2sH)+2sH<D\)。故有 \(s+1\) 个整系数行 \(U_j=(Q_j,P_{j1},\ldots,P_{js})\) 满秩，次数至多 \(D\)，高度至多 \(\exp(O(D\log D))\)，所有常数绝对。

## 计数和下界

行列式的次数至多 \((s+1)D\)，每个指数向量给出不同的 \(m\)，故例外比例至多 \((s+1)D/(K+1)^r=o(1)\)。对其余点，有限 Binet 展开到 \(D+H\) 阶，\(q_i\le D\) 保证系数与余项中的常数均可控制在 \(\exp(O(D\log D))\) 内。于是
\[
 |Q_j(m)h(m/q_i)-P_{ji}(m)|\le m^{-H-1}\exp(O(D\log D)).
\]
沿用[实数端的精确等式](gamma_orbit_harmonic_smooth_zh.md)，把 \(\gamma-D(m)-u/v\) 写成 \(1,h(m/q_i)\) 的组合，乘 \(2mv\) 后系数为整数。只需考虑 \(|u/v|\le2\)，因为 \(D(m)\to\gamma\)。此时系数的对数高度为 \(O(H+\log m)\)，远小于 \(H\log m\)。代入满秩矩阵后，某行得到非零整数，所有误差之和小于 \(1/2\)。再用 \(D\log m=o(H^2)\) 即得结论。

这一改进对数分母界仍为 \(m^{o(1)}\)。若 \(\gamma\) 是固定有理数，\(\gamma-D(m)\) 的对数分母至少为 \((1/2-o(1))m\)。
