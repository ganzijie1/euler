# 欧拉常数研究进展｜对数矩端点与正积分的最低次数

接续[平移与极限关系](gamma_progress_20261223p_zh.md)。本轮没有证明欧拉常数无理。所列研究推导尚待独立复核。

## 有限阶端点和极限

[指数收缩](gamma_period_log_moment_rate_zh.md)和[允许宽度](gamma_period_log_moment_width_zh.md)给出有限阶对数矩条件的两个界。[有理可行性](gamma_period_rational_cone_zh.md)的最低分母前四阶为 \(2,5,26,26\)。

在 Schanuel 猜想前提下，[端点超越性](gamma_period_cone_boundary_zh.md)、[不同阶的联合独立性](gamma_period_cone_joint_zh.md)、[单组节点](gamma_period_cone_nodes_zh.md)和[跨阶节点](gamma_period_cone_allnodes_zh.md)合起来，给出 \(N\ge5\) 时全部端点及各组内部节点比值的联合代数独立性。[对照构造](gamma_period_cone_counter_zh.md)说明端点代数独立仍容许有理极限。

## 指数精度与正性

记 \(G=\sum (u_j\log t+v_j)t^j/j!\)，要求 \(u_j,v_j\) 为整数，\(B=\sum u_j\)，\(A=\sum(u_jH_j+v_j)\) 也为整数。则积分为 \(A-B\gamma\)。

[积分下界](gamma_period_integer_log_gap_zh.md)限制普通整数系数及整数阶乘基的精度。[定量逼近](gamma_period_log_lift_zh.md)经[同余改进](gamma_period_log_explift_zh.md)可将绝对值积分压到 \(|A-B\gamma|+O(e^{-0.025n})\)，条件是 \(|B|\le e^{0.30n}\)。方法用有限域插值解多阶同余，再取整。

[正性构造](gamma_period_log_positive_zh.md)进一步给出当 \(0<A-B\gamma<1\) 时，保持 \(G>0\) 实现这对整数的最低次数满足
\[
 1+N_*(A,B)\asymp1+\log\frac{|B|}{A-B\gamma}.
\]
若 \(\gamma\) 有理，充分小的带符号积分只能为零，构造中会伴随多阶矩同时消失。正性论证需要输入严格正的差值。

## 复算

[系数界检查](../check_gamma_period_integer_gap.py)覆盖至 200 阶。[同余检查](../check_gamma_period_log_explift.py)通过 76 组。[短向量搜索](../search_gamma_period_log_short.py)在 32 阶找到两个线性独立的整数对，区间算术给出带符号积分的绝对值分别小于 \(7.10\cdot10^{-14},7.31\cdot10^{-14}\)。有限数据尚不能保证这种独立性在无穷多阶继续成立。
