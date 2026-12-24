# 全部共轭分支同时逼近且保持满秩平移

在[代数纤维](gamma_residue_fiber_zh.md)中固定 \(h=3\)，\(D=2^n\)。于是 \(\alpha_j^D=20/27\)。定义
\[
 \delta=(1+49D^3)^{-1},\qquad
 x_j=1-\delta+\delta\alpha_j,\qquad
 w_j=\frac{1-x_j}{1-x_j^D},\quad
 I_j=\log w_j+\sum_{k=1}^D x_j^k/k .
\]
这里保留原积分的形式，即在 \(x_j\) 处取同一个有理对数原函数表达式。变动的是代数端点。

因为 \(\delta\equiv1\pmod{49}\)，每个 7 处 \(x_j\equiv\alpha_j\pmod{49}\)，故 \(v_7(1-x_j^D)=1\)，且恰好一项的分子也有赋值 1。由前文，赋值矩阵仍为 \(I-\mathbf1\mathbf1^{\mathsf T}\)，从而 \(w_j\) 的二进 Kummer 平移是整个 \(\mathbb Z_2^D\)。

另一方面，所有共轭点上 \(|1-x_j|\le 2\delta\)。因此
\[
 \sum_{k=1}^D x_j^k/k=H_D+O(D^{-2}),\qquad
 \sum_{k=0}^{D-1}x_j^k=D(1+O(D^{-2})).
\]
这两式由 \(|x^k-1|\le k|x-1|\) 对 \(|x|\le1\) 成立即得。取主值对数，
\[
 I_j=\gamma+1/(2D)+O(D^{-2})
\]
对全部 \(j\) 一致成立。故只有少数分支逼近的障碍可以消除。这里的 \(\gamma\) 来自同一个表达式在 \(x=1\) 的可去极限随 \(D\) 增长的渐近。

## 端点高度的下界

用绝对对数 Weil 高度 \(h\)。由 \(1-x^D=(1-x)/w\) 及标准高度三角不等式，
\[
 (D-1)h(x)-2\log2\le h(w)
 \le (D-1)h(x)+\log D.
\]
右边由 \(1/w=1+x+\cdots+x^{D-1}\) 直接得到。若所有复嵌入均满足 \(|1-x|\le r<1\)，则
\[
 h(x)\ge h(1-x)-\log2\ge\log(1/r)-\log2.
\]
本例 \(h(\alpha)=D^{-1}\log27\)，\(h(1-\alpha)\le\log 2+D^{-1}\log27\)，所以
\[
 h(x)=3\log D+O(1),\qquad h(w)=3D\log D+O(D).
\]
即使只在占比 \(\eta\) 的嵌入上有该上界，也得到 \(h(x)\ge\eta\log(1/r)-\log2\)。因此逼近一个端点在全部分支上同时发生时有高度代价。
