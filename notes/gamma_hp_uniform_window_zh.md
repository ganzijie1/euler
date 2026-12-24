# 对随下标变化的候选作一致估计

沿用[相邻传送](gamma_ein_hp_transition_zh.md)的记号，取既约有理数 \(c=a/b\in[0,1]\)，其中 \(\log b=o(N\log N)\)。候选可以随 \(N\) 改变。固定 \(\lambda>25/7\)，令 \(\delta=|c-\gamma|\)。则
\[
 N^{-4}(\delta+e^{-4\sqrt{\lambda N}})
 \ll_\lambda \max_{N\le n\le\lambda N}K_n(c)
 \ll_\lambda\delta+e^{-4\sqrt N}.
\]
这里没有对 \(\delta\) 作下限假设。

## 两坐标的大小

令 \(A_n=\max(1,|U_n|,|V_n|)\)，\(M_n=D_n A_n\)。由外侧逼近的渐近式及 \(J_n=q_nV_n-n^2q_{n-1}U_n\sim(n!)^2/e\)，有
\[
 n^{-2}(\delta+e^{-4\sqrt n})\ll
 A_n/(nq_n)\ll\delta+e^{-4\sqrt n}.
\]
的确，若 \(\delta\) 大于充分大的常数乘 \(e^{-4\sqrt n}\)，则 \(|U_n|\ge q_n\delta/2\)。其余情形由 \(A_n\gg(n!)^2/(nq_n)\) 得所需下界。故 \(A_n=(n!)^{1+o(1)}\) 一致成立。由格上的抽屉原理得 \(\rho_n\ll\sqrt{M_n}\)，得到结论的上界。

## 区间内必须变化

[公因子凸性证明](gamma_hp_convex_zh.md)对这里的候选仍适用。原证明用到 \(\operatorname{den}(c)\) 的地方只增加 \(o(N\log N)\) 的对数误差。关系高度至多 \((n!)^{1/2+o(1)}\)，五维系统中代入关系及三维尾项估计都只需这个量级。特别是令 \(D'=xq_n+yn^2q_{n-1}\) 时，
\[
 y=(-q_nz-D'U_n)/J_n,\qquad
 x=(V_nD'+n^2q_{n-1}z)/J_n .
\]
所以即使 \(U_n,V_n\) 中某项非常接近零，两个坐标仍有原证明所需的上界。若 \(D'=0\)，两坐标的绝对值均小于 1，矛盾。故整个区间保持同一方向的假设仍导致相同的凸性矛盾。
## 叉积

取发生变化的 \(m=n+1\)。将前一最短关系传到 \(m\) 时高度至多 \(O(m^2\rho_n)\)。叉积是本原整数向量 \(D_m(U_m,V_m,1)\) 的非零整数倍，故
\[
 m^2\rho_n\rho_m\gg D_m A_m.
\]
代入 \(K\) 的定义及 \(D_n\mid mD_m,\ q_m/q_n\sim m\)，得到
\[
 \max(K_n,K_m)\gg m^{-2} A_m/(mq_m).
\]
结合两坐标下界得证。这里本原性由 \(p_n-2H_n q_n\) 与 \(n^2p_{n-1}+1-2H_n n^2q_{n-1}\) 为整数及 \(q_n,n^2q_{n-1}\) 互素可知。
