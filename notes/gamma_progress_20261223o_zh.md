# 欧拉常数研究进展｜Sondow 积分的连续窗口与系数大小

接续[素数对数的秩](gamma_progress_20261223n_zh.md)。本轮没有证明欧拉常数无理。以下是尚待独立复核的研究推导，不主张首创性。

## 经典积分的连续窗口

设 \(a_{m,p}\) 是[经典 Sondow 积分](gamma_sondow_classicalrank_zh.md)中 \(\log p\) 的系数。从 \(m=n\) 起连续的行在素数列上保持线性无关的最大长度 \(r_n\) 满足
\[
 r_n\sim 2n/\log n.
\]
[原先窗口](gamma_sondow_classicalwindow_zh.md)只给出下界常数 \(1/3\)。本轮先在逐整数权重上证明[所有子式的符号](gamma_sondow_total_positive_zh.md)，再由[单列替换估计](gamma_sondow_bulk_ratio_zh.md)比较同一素数各倍数的贡献，得到[渐近长度](gamma_sondow_sharp_window_zh.md)。采用 Schanuel 预印本后，这也给出相同渐近长度的连续积分代数独立性。

[总质量列](gamma_sondow_mass_pivot_zh.md)可和接近 \(2n/\log n\) 个选定的素数列共同保持独立。[中段逆矩阵](gamma_sondow_core_inverse_zh.md)与[权重矩阵逆](gamma_sondow_weight_inverse_zh.md)还给出[奇异值的指数公式](gamma_sondow_singular_entropy_zh.md)。例如窗口长度为 \(\lfloor n/\log n\rfloor\) 时，最小奇异值的对数除以 \(n\) 趋于约 \(1.281665\)。

## 整数权重

对 \(o(n)\) 长度窗口，若整数权重的一范数为 \(e^{o(n)}\)，且剩余的 \(\gamma\) 系数非零，则[几乎每个 \(p\le n\) 的对数都出现](gamma_sondow_dense_logs_zh.md)。这由中心二项式系数的公共因子和逐剩余类同余得到。

[路径检验](../check_gamma_sondow_paths.py)覆盖前 60 行和 29450 个底段插入，另有[15525 个连续子式](../check_gamma_sondow_minors.py)的整数检验。这些检验不替代渐近证明。

## 尚未控制的量

奇异值和同余都限制形式系数。将它们与实际的 \(\log p\) 相乘求和后，实数值仍可能非常小。若假定 \(\gamma=u/v\)，必须另行给出相应实数线性式的下界，或找到能保留非零 \(\gamma\) 系数且精确消去对数的其他构造。

补充检验在四行窗口中逐个删除起点，穷举剩余顶段的不相交路径族，检查插入后的步长、不相交性以及各首次碰撞时间的次序。共 5040 组全部通过。

