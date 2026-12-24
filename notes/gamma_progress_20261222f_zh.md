# 欧拉常数研究进展｜有理网格、平移条件与高阶矩

尚未证明 \(\gamma\) 无理。以下为研究草稿，未作首创性判断，仍需独立审阅。[上一轮记录](gamma_progress_20261222e_zh.md)中讨论了固定倍数区间的整数权重。

## 主要结果

令 \(h_i=H_i-1/(2i)\)，\(N\) 取二次幂。给定整数质量 \(A\)、整数调和值 \(B\)、正有理数 \(r\)。对下标 \(i\ge N\) 的有限支撑整数权重，要求
\[
 \sum w_i=A,\quad \sum w_i h_i=B,\quad \prod i^{w_i}=r,\quad
 \sum w_i i^{-2j}=0\quad(1\le j<n).
\]
令 \(n\to\infty,\ n^3\log(2n)=o(\log\log N)\)。[切比雪夫主项](gamma_tree_chebyshev_sharp_zh.md)和[清分母估计](gamma_tree_grid_resultant_zh.md)给出
\[
 \frac{2^{1-2n}|B_{2n}|}{2n\,N^{2n}}\min\sum |w_i|
 =|B-A\gamma-\log r|+o(1).
\]
核心步骤是[有理网格引理](gamma_tree_all_orders_zh.md)，先证在所有细分网格上同一组差分关系迫使整数坐标为多项式，再得到连续分母的有理修正。已用[分数核算](../check_gamma_grid_orders.py)验证 40 个阶数、640 个调和值恒等式。[倒数平方](gamma_tree_cubic_lift_zh.md)和[四次方](gamma_tree_quintic_lift_zh.md)另有有限矩阵检验。

## 与对数轨道的关系

[固定路径](gamma_tree_rotation_kummer_zh.md)取 \(r=3\)，保留非平凡的 Kummer 平移。无需倒数矩时，得到无理性的单组整数判据。[有限层](gamma_tree_rotation_precision_zh.md)及[多条路径](gamma_tree_rotation_multi_zh.md)的构造解释了哪些近似条件也会允许零质量解。仍缺证明固定 \(r=3\) 时存在可变整数输出使归一化成本趋零的独立方法。

[对偶判据](gamma_tree_rotation_dual_zh.md)给出相位下界和有理线性规划。另一个[三点判据](gamma_tree_rotation_three_zh.md)等价于一系列显式有理开区间中，无穷多次出现分母不超过 \(2^a\) 的分数。尚无证明这种命中无穷多次的估计。
