# 增加对数导数非负性时的有限障碍

设 p 为素数，F 为实系数、常数项为 1 的次数 \(n=2d>0\) 多项式，根全在 \(|X|=p^{-1/2}\) 上。写
\[
 X\frac{d}{dX}\log\frac{F(X)}{1-X}=\sum_{j\ge1}b_jX^j.
\]
则某个 \(1\le j\le2n+5\) 满足 \(b_j<0\)。因而 \(\zeta(s)F(p^{-s})\) 的负对数导数在某个 \(p^j\) 处出现负系数。这里不要求前缀和或多项式系数的整性。

把 F 写成 \(\prod_{i=1}^n(1-\sqrt p\,e^{i\theta_i}X)\)，记
\(S_j=\sum_i e^{ij\theta_i}\in\mathbb R\)，则 \(b_j=1-p^{j/2}S_j\)。若前 K 项均非负，必有 \(S_j\le p^{-j/2}\)。

取 \(w_j=1-j/(K+1)\)。由
\[
 1+2\sum_{j=1}^K w_j\cos(jt)
 =\frac1{K+1}\left|\sum_{h=0}^K e^{iht}\right|^2
\]
分别对根角度与两两角度差求和，对角项单独保留，得
\[
 \sum w_j S_j\ge-n/2,\qquad
 \sum w_j S_j^2\ge n(K+1-n)/2.
\]
在 \(-n\le S_j\le p^{-j/2}\) 上有
\(S_j^2\le -nS_j+n p^{-j/2}+p^{-j}\)。
故
\[
 K+1\le 2n+2/(\sqrt p-1)+2/(n(p-1)).
\]
当 \(n\ge2,\ p\ge2\)，右边小于 \(2n+6\)。取 \(K=2n+5\) 矛盾。

## 正系数可以保持多久

对[最小位移修正](gamma_cm_dickmanprimeextreme_zh.md) \(F=1-X^d+p^dX^{2d}\)，有 \(b_j=1\) 对 \(j<d\)，而 \(b_d=1-d\)。因此在 \(d\ge2\) 时，首次失去非负性的下标可以随次数线性增长。
