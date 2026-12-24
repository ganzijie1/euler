# 使趋向欧拉常数的共轭分支占比趋于 1

用[代数纤维](gamma_residue_fiber_zh.md)中的 \(\alpha_j,D\)。把对数端点换为
\[
 v_j=(1-\alpha_j)/D,\quad
 J_j=\log v_j+H_D+\sum_{k=1}^D\alpha_j^k/k .
\]
在 7 处的赋值矩阵现为单位矩阵，全部二进平移保持。对 \(j\ne0\) 已有
\[
 |J_j-\gamma|\le O(1/D)+\frac1{2\min(j,D-j)} .
\]
所以除任意缓慢增长且为 \(o(D)\) 的两端下标区间外，都一致趋于 \(\gamma\)。这一步利用了额外的 \(H_D-\log D\) 项。它本身携带了所研究的极限，所以不能把共轭分支多当成关于 \(\gamma\) 的独立证据。

## 用指数精度逼近大部分分支

取整数 \(M\ge1\)。把上式的最后一个和换成
\[
 \sum_{k=1}^M \frac{((1+\alpha_j)/2)^k}{k}-\log 2 .
\]
由 \(1-\alpha_j=2(1-(1+\alpha_j)/2)\)，这相当于对数端点取 \((1-\alpha_j)/(2D)\)，7 处赋值仍不变。对固定 \(0<\delta<1/2\)，当 \(\delta D\le j\le(1-\delta)D\)，有
\[
 |(1+\alpha_j)/2|\le r_\delta=\max(1/2,\cos(\pi\delta))<1
\]
（模长是半径的凸函数）。因此误差相对于 \(H_D-\log D\) 至多为 \(r_\delta^{M+1}/((M+1)(1-r_\delta))\)。
