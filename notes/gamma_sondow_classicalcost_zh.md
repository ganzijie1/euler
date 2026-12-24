# 经典积分消去对数的三个尺度

取 [Sondow 积分](gamma_sondow_classicalrank_zh.md) \(I_n,\ldots,I_{n+r-1}\)，整数权重 \(c_j\)，记 \(H=\sum |c_j|\)，\(m=n+r-1\)，假设 \(r=O(n)\)。要求素数对数全部消去，剩下
\[
 \sum_{j=n}^m c_j I_j=C\gamma-A,\qquad
 C=\sum_{j=n}^m c_j\binom{2j}j,\quad D_{2m}A\in\mathbb Z .
\]

## 非零权重的最短长度

由[连续窗口](gamma_sondow_classicalwindow_zh.md)，任何非零权重至少需要
\[
 r\ge(1/3-o(1))n/\log n .
\]
反过来，固定 \(\delta>0\)，取 \(r=\lceil(2+\delta)n/\log n\rceil\)。因 \(\pi(2m)=(2+o(1))n/\log n\)，用有理线性代数可同时消去 \(C,A\) 和所有对数，得到非零整数权重。故只求非零权重时，最短窗口有确定的数量级。

## 非零质量的代价

如 \(C\ne0\)，对分子应用[单位根筛](gamma_sondow_massbarrier_zh.md)，角点消失阶至少 \(2n\)，故
\[
 \log|C|\ge\sum_{\sqrt{2m}<p\le2n}
 \left(\left\lceil\frac{2n}{p-1}\right\rceil-1\right)\log p
 \ge n\log n-O(n).
\]
于是 \(\log H\ge n\log n-O(n)\)。另一方面
\[
 I_j\le16^{1-j}I_1,\qquad I_j\ge e^{-O(j)}
\]
分别由 \(x(1-x)y(1-y)\le1/16\) 和限制到 \([1/3,2/3]^2\) 得到。故 \(\sum |c_j| I_j\ge e^{n\log n-O(n)}\)。用三角不等式直接估计无法证明非零质量组合趋零。

## 零质量与非零有理值

当 \(C=0,A\ne0\) 时，有
\[
 1/D_{2m}\le |A|\le H16^{1-n}I_1,\qquad
 \log H\ge n\log16-2m-o(n).
\]
因此 \(r=o(n)\)，\(\log H\le(\log16-2-\delta)n\) 时，只要对数消去就必有 \(C=A=0\)。

## 短权重确实存在

若 \(n/\log n=o(r)\) 且 \(r=o(n)\)，则能找到 \(\log H=O(n^2/(r\log n))=o(n)\) 的非零权重，使积分精确为零。将对数行和 \(C,A\) 两行乘以 \(D_{2m}\) 得 \(s=\pi(2m)+2\) 行的整数矩阵，元素绝对值至多 \(e^{K n}\)，\(K\) 为固定常数。对 \(0,\ldots,B\) 的 \(r\) 维整数盒，像数至多
\((2rBe^{Kn}+1)^s\)。取 \(B=\lceil e^{3Kns/r}\rceil\)，因 \(s=o(r)\)，像数严格小于 \((B+1)^r\)。两点相减即可。代入上一段可知，在此范围内只要求对数消失也不会自动得到非零积分。

这些界共同指出了此方法需要的算术信息。对经典积分做整数线性组合时，必须在至少 \(n\log n-O(n)\) 的对数高度上利用正负抵消，才能留下非零质量。低高度的齐次求解会落入精确零关系。
