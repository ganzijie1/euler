# 欧拉常数研究进展｜固定倍数区间的整数修正

尚未证明欧拉–马歇罗尼常数无理。以下研究推导待独立复核，未作首创性判断。[前一轮记录](gamma_progress_20261222d_zh.md)讨论了树函数逼近。

令 \(h_j=H_j-1/(2j)\)，取 \([N,12N]\) 上的整数权重，要求 \(\sum w_j\log j=0\)，记 \(A=\sum w_j,\ B=\sum w_jh_j\in\mathbb Z\)。

## 本轮核心推导

[旋转关系](gamma_tree_rotation_zh.md)利用二倍、三倍伸缩和 \(\log_2 3\) 的无理性，证明了调和数差分的整数关系能用每行至多四个非零坐标、高度 \(O(N)\) 的一族向量张成实核。10 组精确计算已验证矩阵秩和有理回代。[短向量与随机取整](gamma_tree_rotation_sparse_zh.md)将修正任意允许分母的 \(O(N^{-2})\) 余差所需的总权重控制在 \(O(N^2/\log N)\)，且最坏情形同阶。

[最优总成本](gamma_tree_rotation_optimal_zh.md)给出固定输出下
\[
 \lim N^{-2}\min\sum|w_j|=50.1665676\ldots\,|B-A\gamma|.
\]
若同时取两组输出，要求行列式为一，最小化两组总权重中的较大者，除以 \(N^2\) 后的极限在 \(\gamma=p/q\) 既约时为 \(24/(q(1-12^{-2}))\)，无理时为零。能否直接证明该极限为零仍是核心缺口。

## 其他尺度

[加权总成本](gamma_tree_projection_zh.md)和[二次代价](gamma_tree_energy_zh.md)给出另两种精确极限。[大素数约束](gamma_tree_band_mobius_zh.md)则说明如果在任意固定倍数区间内能以 \(N^{o(1)}\) 的高度无穷多次得到非零质量，那么 \(\gamma\) 有理或无理性指数至少为 \(571/40\)。以黎曼猜想为附加条件，后者加强为 Liouville 数。[秩检验](gamma_tree_band_rank_zh.md)发现部分区间允许质量为一的整数解，但不保证高度小。

本轮使用的是调和数恒等式、整数格和实数逼近。[指数周期的轨道问题](gamma_openai_gap_matrix_zh.md)仍未解决。
