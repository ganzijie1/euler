# 欧拉常数研究进展｜质量为一的伸缩与分母修正

目前尚未证明欧拉–马歇罗尼常数无理。以下是研究草稿，需要独立复核，未作首创性判断。[前一阶段](gamma_progress_20261222c_zh.md)记录了函数代数独立性与整数点插值。

## 两个方向的差别

在树函数部分和 \(S_m\) 上，取 \(\lceil\theta N\rceil\le m\le N,\ 0<\theta<1/3\)，令整数权重 \(a_m\) 消去每个素数的对数，并使 \(B=\sum a_m S_m\) 为整数。记 \(A=\sum a_m\)。[全部可行格](gamma_tree_all_volume_zh.md)与[另加 \(A=B=0\) 的格](gamma_tree_zero_volume_zh.md)的余体积对数都有主项 \((1-\theta^2)N^2/2\)。因此比较这一主项不能识别短向量的输出。[末系数的累计代价](gamma_tree_pivot_sum_zh.md)为 \(N^2/2+o(N^2)\)。[局部赋值](gamma_tree_pivots_zh.md)已精确检验 376 个参数对。

[伸缩正性](gamma_tree_dilation_zh.md)给出一组概率分布，整数倍 \(d\) 的伸缩把原阶数 \(k\) 映到区间 \([k,dk]\)，[主要集中](gamma_tree_dilation_limit_zh.md)在 \(\sqrt d\,k\) 附近。利用它在 \(n\le m\le 2n+4\) 的窗口里，[实输出的二维面积伸缩因子](gamma_tree_probability_zh.md)对数为 \(-n\log|\rho|+O(\log n)\)，其中 \(|\rho|=8.075566\ldots\)。尚缺同时控制两个独立整数输出的最小权重。

## 已消去全部对数的质量为一逼近

[二倍构造](gamma_tree_probability_zh.md)的误差为 \(O((\log n)|\rho|^{-n}/\sqrt n)\)，且每三个连续误差的最大绝对值达到这一数量级。[矩系数](gamma_tree_dyadic_cost_zh.md)的公分母对数主项为 \(3n^2\log 2/\pi^2\)。

[混合伸缩与逐段修正](gamma_tree_many_repair_zh.md)在偶数阶将公分母对数上界降到 \(O(n\log n)\)，与原逼近只差至多 \(10^{-n}\)。[精确检验](verify_gamma_tree_repair.py)覆盖 19 个偶数阶、791 个素数条件。在这段支撑范围内，[全部节点权重的公分母](gamma_tree_mass_lower_zh.md)不能再降到指数级，最终有理数仍可能发生额外约分。

[放大节点](gamma_tree_large_scale_zh.md)使误差主项可以确定符号，量级为 \((\log n)/(n(2\pi b)^n)\)，但 \(b\ge n^2\) 时最终约分后的分母对数至少为常数乘 \(nb^2\)。这排除了直接使用该两尺度组合来证明无理性。
