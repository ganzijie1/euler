# 对数坐标在极限之前和之后置零

允许权重的对数和等于 \(l\log2\)，其中 \(l\in\mathbb Z\)。取三元组
\[
 (b,l,A)=\left(\sum_i w_i,l,\sum_i w_i h_i\right)
 \in\widehat{\mathbb Z}^2\times\mathbb A_f.
\]
保留[阿代尔极限](gamma_bt_binetgraph_zh.md)的实核趋零要求，支撑区间下端常数和消矩阶数的常数可减半。则即使要求 \(b=0\) 恒成立，极限也包含
\[
 \{0\}\times\widehat{\mathbb Z}\times\mathbb A_f .
\]
特别是 \((0,0,1)\) 无条件出现。若要求每一步就有 \(l=0\)，该点的出现则等价于欧拉常数无理。

## 证明

先实现固定 \(l\in\mathbb Z\) 和有理 \(a\) 的近似最优核。权重 \(v\) 取自[质量一逼近](gamma_bt_binetjetsquare_zh.md)，支撑上限取至多 \(N/4\)。令 \(\delta_2*v\) 将每个下标翻倍。则
\[
 u=l(\delta_2*v-v),\qquad
 K_u(t)=l(K_v(t/2)-K_v(t)).
\]
质量为零，对数和恰为 \(l\log2\)，倒数矩仍消失。由积分权密度 \(\rho(t)=2/(t(e^{2\pi t}-1))\) 满足 \(2\rho(2t)\le\rho(t)/2\)，故 \(\|K_u\|_*\to0\)。于是 \(A(u)\to l\log2\) 于实端。在 \(N\) 充分大时，\(a-A(u)\) 属于[相位修正](gamma_bt_binetrepairphase_zh.md)的输出格。施加相应修正，得到 \(A=a\) 且绝对积分趋于 \(|l\log2-a|\)。支撑、阶数与高度只需固定常数调整。

由 \(\log2\) 的无理性，与[阿代尔二分证明](gamma_bt_binetgraph_zh.md)同样的无理旋转论证可令 \(l,a\) 分别趋向任意指定的两坐标，同时使 \(|l\log2-a|\to0\)。对每一对选足够大的 \(N\) 即得。

因此，要由放宽后的三坐标系统推出无理性，仍需说明取极限与取精确的零对数纤维在该点可交换。这个命题不能仅凭逐层线性运算的连续性得到。
