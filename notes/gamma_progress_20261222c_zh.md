# 欧拉常数研究进展｜Charlier 展开与树函数反演

尚未证明欧拉–马歇罗尼常数 \(\gamma\) 无理。以下为本轮研究推导，未作首创性判断，需独立复核。[前次进展](gamma_progress_20261222b_zh.md)记录了矩展开和素数分块。[一千万位分母下界](gamma_ten_million_bound_zh.md)仍只覆盖有限范围。

## 从辅助函数到整数点

[Charlier 展开](gamma_charlier_zh.md)给出 \(A_n\in\mathbb Q\) 逼近 \(\gamma+\log n\)，主误差含 \(e^{-n/2}/n\) 和余弦因子。[整函数](gamma_charlier_entire_zh.md)满足
\[
 V(n)=n^n,\qquad V'(n)=n^n(1+A_n-\gamma),\qquad n\ge1 .
\]
[三个亚纯辅助函数](gamma_charlier_independence_zh.md)可用整数点的极点和相位证明代数独立。它们的截断同余还给出固定次数多项式组合的分母主项。这条路线借用了从函数关系到特殊值关系的研究思路。函数独立性还未转化成所需的单点结论。[增长估计](gamma_charlier_balance_zh.md)说明特定乘法归一化同时消去了 \(\gamma\)。

## 直接的有理逼近

用[四项 Laguerre 迹](gamma_laguerre_trace_dyadic_zh.md)能精确消去阶乘对数并令 \(\gamma\) 系数为 1。实误差为 \(\exp(-(0.7015254\ldots+o(1))n)\)，分母至少为 \(\exp((14-o(1))n)\)。这排除了直接清分母的做法。另有[矩阵行列式估计](gamma_laguerre_jensen_zh.md)和[整数点判据](gamma_laguerre_jensen_count_zh.md)，后者仍需要不依赖无理性假设的计数上界。

## 目前的整数线性式

通过[树函数反演](gamma_charlier_tree_zh.md)得到
\[
 S_m=\frac{1}{m!}\sum_{j=1}^m(-1)^{m-j}\binom mj j^m(H_j-\log j),\qquad
 |S_m-\gamma|\ll 8.07556^{-m}/\sqrt m .
\]
见[级数](gamma_tree_coefficients_zh.md)和[鞍点证明](gamma_tree_radius_zh.md)。取 \(n=\lceil0.49N\rceil\)，在 \(n\le m\le N\) 用整数权重 \(a_m\)。三个结论分别是

* [计数](gamma_tree_siegel_zh.md)得到非零向量，\(\max|a_m|\le e^{1.01N}\)，对数全部消去，\(B=\sum a_m S_m\) 为整数。令 \(A=\sum a_m\)，则 \(|B-A\gamma|\to0\)。
* [输出秩](gamma_tree_rank_zh.md)保证放开大小后有两组独立的整数对 \((A,B)\)。[局部分析](gamma_tree_index_zh.md)排除一段大素数的整除限制。
* [总体积](gamma_tree_volume_zh.md)给出较短窗口中消去大素数对数时的一组独立向量所需代价。[显式权重](gamma_tree_filter_zh.md)的分母代价过大。

若能在无穷多个 \(N\) 上同时实现前两条，就能证明无理性。已知有线性多个独立权重会使 \(A=B=0\)，单靠计数中的非零向量无法完成这一步。
