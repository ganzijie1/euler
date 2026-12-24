# 目标为欧拉常数时的精确最小代价

沿用[最小代价](gamma_fredholm_centered_sharp_zh.md)中双侧容差 \(3d_{n-1}\)，\(B=\operatorname{lcm}(1,\ldots,2n)\)。对充分大的 \(n\)，有
\[
 M_n(\gamma)=\frac{BH_n-3n\binom{2n}n}{2}.
\]
证明中只用实端 Taylor 展开和整数矩，独立于有关 Schanuel 猜想的预印本。

## 第一个未消失的奇次矩

置 \(a_j^0=B w_j\)，即[对称乘积](gamma_fredholm_centered_zh.md)的原始指数。令 \(C=\binom{2n}n,\ s=(-1)^{n-1}\)，定义
\[
 v_j=(-1)^{n-j}\frac{j}{n}\binom{2n}{n-j}.
\]
其绝对值等于 \(\binom{2n-1}{n-j}-\binom{2n-1}{n-j-1}\)，故 \(v_j\) 是整数且 \(\sum|v_j|=C/2\)。由 \(w_{n-1,j}/w_{n,j}=1-j^2/n^2\) 得 \(\sum|w_{n,j}|-\sum|w_{n-1,j}|=1/(2n)\)，所以 \(\sum|a_j^0|=BH_n/2\)。

原始误差为 \(sE\)，其中
\[
 E\sim\frac{(n!)^2}{(2n+1)B^{2n}},\qquad
 \frac E{d_{n-1}}\sim\frac1{BC}.
\]
故 \(a^0\) 可行。任一极小向量 \(a\) 的差 \(z=a-a^0\) 满足 \(\sum|z_j|\le BH_n\) 和 \(\sum jz_j=0\)。若 \(z\ne0\)，取首个非零奇次矩 \(A=\sum j^kz_j\)，则 \(3\le k\le2n-1\)，由 Vandermonde 可逆性即得。又
\[
 \frac{A}{k!}=\sum_j z_j\binom{j+(k-1)/2}{k}\in\mathbb Z,
\]
因为该二项式的分子为首一奇多项式。

因此 \(\sum z_j\ell_j\) 的首项为 \(2\zeta(k) A/(k B^k)\)，后续各项之和与首项之比的绝对值至多
\[
 O\!\left(\frac{H_n n^2}{B}\frac{n^k}{k!}\right)
 \le O(H_n n^2 e^n/B)=o(1).
\]
若 \(k\le2n-3\)，绝对值至少为 \((2-o(1))(2n-4)!/B^{2n-3}\)，远大于 \(3d_{n-1}+E\)。故 \(z\) 的前 \(n-1\) 个奇次矩全为零。由差分公式与 Vandermonde 秩，\(z=l v\)，且 \(v_n=1\) 使 \(l\) 为整数。

## 最后一维的端点

写 \(d=d_{n-1}\)。由[整数差分的导数估计](gamma_fredholm_centered_sharp_zh.md)，
\[
 \sum v_j\ell_j=T_{n-1}/n,\qquad
 0\le T_{n-1}/d-1=O(n^4/B^2).
\]
这里将相对余项的二项级数从二次开始求和即可。由于 \(C\le4^n,\ \log B=2n+o(n)\)，有
\[
 3(T_{n-1}-d)<E<d/n
\]
对充分大的 \(n\) 成立。所以 \(|sE+lT_{n-1}/n|\le3d\) 迫使 \(|l|\le3n\)，且 \(l=-3ns\) 可行。对每个坐标，
\[
 a_j^0/v_j=s\frac{Bn}{Cj^2},\qquad B/(Cn)>3n
\]
最终成立。故可行范围内绝对值和随 \(sl\) 严格增加，取 \(l=-3ns\) 达到唯一极小值。代入得到公式。

这一结论给出有理性假设下必须出现的整数极小值。要排除某个固定有理 \(b\)，仍须独立证明其极小值不可能最终等于上式。
