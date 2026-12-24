# 欧拉常数研究进展｜二阶积分与三阶逼近临界带

接续[正积分的最低次数](gamma_progress_20261223q_zh.md)。尚未证明 \(\gamma\) 无理。以下推导均待独立复核。

## 二阶积分

[平方分母](gamma_period_log_second_zh.md)、[精确步长](gamma_period_log_grid_zh.md)、[全部素数幂](gamma_period_log_allpowers_zh.md)将二阶对数积分归约到 \(D_n=\operatorname{lcm}(1,\ldots,n)\) 的格点上。[多矩同时调整](gamma_period_log_vector_grid_zh.md)及[两阶同余](gamma_period_log_doublejet_zh.md)说明即使强制许多普通矩消失，多个对数矩仍可同时独立移动。假设 \(\gamma=A/B\)，二阶量可达到 \(\|D_n B\zeta(2)\|/D_n\) 的绝对值。若能进一步对所有大 \(n\) 保证 \(o(1/(n D_n))\)，相邻有理数将被迫相等，矛盾。目前缺少这一节省。

## 尺度和逼近

[Schanuel 下的尺度零点](gamma_period_log_scalezeros_zh.md)给出一种充分条件。如果能找到相差非单位代数倍率的两正零点，就能推出 \(\gamma\) 超越。尚无这样的例子。

对 [Kalisch 等人的递推](https://arxiv.org/abs/2610.13919)，[正交性](gamma_period_cmf_zeros_zh.md)给出三阶伴随解的全部正根及条件联合独立性。[临界多项式](gamma_period_cmf_wronskian_zh.md)有显式 Rodrigues 公式，其值在 \(1\) 处对任何 \(n\ge2\) 非零。[初等下界](gamma_period_cmf_barrier_zh.md)和[渐近常数](gamma_period_cmf_edge_zh.md)确定首根与归一化临界点同为 \((4/27+o(1))d^3/n^2\)，其中 \(1\ll d\ll n\) 要求 \(d\to\infty,d/n\to0\)。

[Airy 临界带](gamma_period_cmf_airy_zh.md)中远离零点的误差只在 \(n^{2/3}\) 的对数尺度，未抵消 \(n\log n\) 量级的分母对数。[整数点计数](gamma_period_cmf_sparseedge_zh.md)、[形式曲线](gamma_period_cmf_formal_zh.md)、[迹条件](gamma_period_cmf_trace_zh.md)合起来给出候选上界，在 \(N\le n\le2N\) 中，固定宽度的缩放临界带只有 \(O_\epsilon(N^\epsilon)\) 个参数对可能有 \(\exp(-6r^2)\) 以下的误差。迹计算初版漏去高阶项，修正后两项仍互素。这个界没有排除无穷多个稀疏的参数对。
