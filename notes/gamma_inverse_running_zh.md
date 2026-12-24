# 允许分母随阶数变化的纯有理判据

设 \(X_d\) 是[单位质量构造](gamma_inverse_one_zh.md)中取 \(N=d^3\) 得到的调和值，\(d\) 为偶数。只需用到 \(|\gamma-X_d|\le d^{-d}e^{O(d)}\)。令
\[
 L_d=\operatorname{lcm}(1,\ldots,d),\qquad
 \Delta_d=\min_{1\le m\le d}\operatorname{dist}(m L_d X_d,\mathbb Z).
\]
则
\[
 \gamma\notin\mathbb Q
 \quad\Longleftrightarrow\quad
 \Delta_d\ge d^{-5}\ \text{对无穷多个偶数 }d\text{ 成立}.
\]
每个有限参数的检验只涉及整数和有理数，也可由 \(L_dX_d\) 的连分数快速计算。

## 证明

由抽屉原理 \(\Delta_d\le1/d\)。取到最小值的 \(m_d\)，令 \(j_d\) 为相应最近整数。由 \(d L_d|\gamma-X_d|=o(d^{-5})\)，命中判据时
\[
 \tfrac12d^{-5}<|m_d L_d\gamma-j_d|<2/d.
\]
这若发生无穷多次，即得无理性。

若最终都未命中，则 \(|m_d L_d\gamma-j_d|\le2d^{-5}\)。设 \(r_d=j_d/(m_d L_d)\)，由 \(L_d\mid L_{d+2}\)，
\[
 m_dm_{d+2} L_{d+2}|r_{d+2}-r_d|
 \le 2m_d(d+2)^{-5}+2m_{d+2} d^{-5}(d+1)(d+2)=o(1).
\]
左边是整数，故 \(r_d\) 最终为常数，其极限为 \(\gamma\)。这还说明阈值可提高到 \(1/(4d^3)\)，因为改用 \(2/(4d^3)\) 的误差界后右端至多 \(1/2+o(1)\)。

每个 \(mL_d\) 的素数幂因子都不超过 \(d^2\)。因此所选 \(r_d\) 与原始 \(X_d\) 的差可按[调和值投影](gamma_inverse_free_zh.md)以质量零、对数和零及前 \(d/2\) 个倒数偶次矩为零的整数修正实现。判据不要求修正后的绝对积分仍有原有上界。

## 局限

这里证明的是等价性。若把 \(X_d\) 换成任何同等精度收敛到 \(\alpha\) 的有理数列，证明逐字适用于 \(\alpha\)。还缺少依赖具体差分结构的无穷性证明。

