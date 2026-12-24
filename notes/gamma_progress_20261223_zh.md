# 欧拉常数研究进展｜网格分母、稀疏性与零点估计

本轮尚未证明欧拉–马歇罗尼常数无理。以下是接续[高阶矩研究](gamma_progress_20261222f_zh.md)的推导，未作首创性判断，仍需独立复核。

## 三个可复核的结果

1. 对阶数 \(s\ge1,d=2s\)，[高阶网格](gamma_tree_all_orders_zh.md)从偶整数开始的差分行，其最小正整数倍数为 \(2^{d+1}\)。允许所有有理细分。证明使用[有限周期](gamma_tree_grid_torsion_zh.md)和[模素数消元及二次幂下界](gamma_tree_grid_odd_zh.md)。[分数与同余检验](../check_gamma_grid_orders.py)覆盖前 40 阶。
2. 对调和值的[加权网格](gamma_tree_grid_divisible_zh.md)，单个素数分母 \(p\) 的最小修正成本是 \(p^{d+1}(\log p)^{d+2+o(1)}\)。上下界见[小值估计](gamma_tree_grid_logcost_zh.md)。[一般分母](gamma_tree_grid_primepowers_zh.md)按素数幂分块，[细分检验](../check_gamma_grid_carry.py)共 45 组。
3. 采用 \(h_j=H_j-1/(2j)\)，在 \([N,CN]\) 上取非零总质量的整数权重，总绝对值为 \(N^{O(1)}\)。若非零项数至多 \(N^{19/20-\epsilon}\)，则调和值的既约分母至少为 \(e^{cN}\)，见[素数分母下界](gamma_tree_boundary_primecost_zh.md)。[高阶修正算法](gamma_tree_grid_pivots_zh.md)用 \(\asymp N/\log N\) 个坐标得到整数输出，连续分母的[测试](../check_gamma_grid_pivots.py)覆盖 18 组。

## 哪些条件仍然不足

[固定路径判据](gamma_tree_rotation_kummer_zh.md)需要总权重为 \(o(N^2)\)，且乘积固定为 3。稀疏性结论只控制非零坐标个数。高阶修正保留的对数和始终为零，故还缺独立产生非零路径且代价足够小的方法。

对指数积分辅助多项式，[完整圆周及圆弧](gamma_ein_green_ring_zh.md)和[多个零点](gamma_ein_green_samples_zh.md)的估计给出用原点高阶消失提取另一端整数系数的精度限制。[有限零点](gamma_ein_near_one_zh.md)本身就能强制较高的系数消失阶。这些限制针对具体提取步骤，尚未解决指数周期关系沿算术轨道保持的问题。
