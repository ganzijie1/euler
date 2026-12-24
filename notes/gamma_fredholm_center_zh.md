# 连续整数节点与清分母后的误差

取 \(p=2m+1\) 为奇素数，\(D_m=\operatorname{lcm}(1,\ldots,2m)\)，设
\[
 c_j=\frac{(-1)^{j-1}}j\frac{\binom{2m}{m-j}}{\binom{2m}m},
 \qquad
 B_m=\prod_{j=1}^m
 \left(\frac{\Gamma(1-j/p)}{\Gamma(1+j/p)}\right)^{pD_mc_j}.
\]
则全部指数为整数，且
\[
 0<(-1)^{m-1}(\log B_m-D_m\gamma)
 =\exp(-(3\log3-2+o(1))m).
\]

## 最小公分母

对次数至多 \(2m\) 的多项式 \(f\)，在 \(-m,\ldots,m\) 上作 Lagrange 插值再在零点求导，得到
\[
 f'(0)=\sum_{j=1}^m c_j(f(j)-f(-j)).
\]
每个基多项式在全部连续节点上的值为整数，故 Newton 插值把它写成 \(\binom{t+m}k\) 的整数线性组合。用 Vandermonde 恒等式改写为 \(\binom tk\) 的整数线性组合。因 \(\binom tk\) 在零点的导数为 \((-1)^{k-1}/k\) 对 \(k>0\) 成立，故 \(D_m c_j\) 均为整数。反过来直接应用导数公式于 \(\binom tk\) 就知道公分母必须被每个 \(k\le2m\) 整除。因 \(p>2m\)，乘 \(p\) 不改变这个结论。即便允许更多整数节点，凡能对所有这些多项式精确求导的有理权重都有同一下界。

## 实误差

用[对称插值](gamma_fredholm_odd_zh.md)的积分恒等式，把节点改成 \(a_j=j\)，得到 \(L_j=2jc_j\) 及
\[
 (-1)^{m-1}(\log B_m-D_m\gamma)=
 D_m\sum_{n\ge1}\int_0^1
 \prod_{j=1}^m\frac{t^2j^2}{n^2p^2-t^2j^2}\,dt .
\]
与 \(n=t=1\) 处比较，右边介于 \(e^{-O(1)}D_m Q/m\) 与 \(\zeta(2m)D_m Q\) 之间。下界只取 \(n=1,\ 1-1/m\le t\le1\) 并注意在 \(m\ge2\) 时对数导数为 \(O(m)\)。这里
\[
 Q=\prod_{j=1}^m\frac{j^2}{p^2-j^2}
 =\frac{p(m!)^3}{(3m+1)!}.
\]
Stirling 公式和素数定理给出所述指数。

## 对无理性的确切要求

沿这些素数，无理性等价于无穷多次有
\[
 \|\log B_m\|_{\mathbb R/\mathbb Z}>
 |\log B_m-D_m\gamma|.
\]
若 \(\gamma\) 有理，则 \(D_m\gamma\) 最终为整数，故不等式不可能成立。反向若仅有限次成立，则 \(\|D_m\gamma\|\le 2\exp(-(3\log3-2+o(1))m)\)。把连续两个奇素数对应的 \(m,m'\) 配对，\(D_{m'}/D_m\) 为整数，且由素数定理 \(m'/m\to1\)，故这个比值为 \(\exp(o(m))\)。将 \(D_m\gamma\) 的最近整数乘此比值就必是 \(D_{m'}\gamma\) 的最近整数。最近整数除以对应的 \(D_m\) 最终恒定，极限为 \(\gamma\)，故 \(\gamma\) 有理。

同一论证允许把右端替换为任意 \(e^{-\eta m}\)，其中 \(0<\eta<3\log3-2\)。奇权重的非消失能排除 \(\log B_m\) 恰为整数，但不能给出所需的距离下界。
