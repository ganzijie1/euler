# 短区间内最短整数关系的极限公式

沿用[两端约束](gamma_ein_hp_two_ends_zh.md)，令 \(H_N=\lceil N/(\log N)^{1/4}\rceil\)。对 \(c=a/b\in[0,1]\) 定义
\[
 K_n(c)=\frac{\rho_n(c)^2}{D_n(c)n q_n},\quad
 D_n(c)=\operatorname{den}(2H_n^{\rm harm}-c),\qquad
 R_N(c)=\max_{N\le n\le N+H_N}K_n(c).
\]
这里 \(H_n^{\rm harm}\) 是调和数。对 \(b\le\exp(C_0 N)\) 有一致公式
\[
 \log R_N(c)=\log\big(|\gamma-c|+e^{-4\sqrt N}\big)
 +O_{C_0}\big(\sqrt N/(\log N)^{1/4}\big).
\]

写 \(M_n=D_n(c)\max(1,|U_n|,|V_n|)\)，\(A_n=M_n/(D_n(c)nq_n)\)。由近似误差和 \(V_n=n^2U_{n-1}+1\)，
\[
 A_n\ll|\gamma-c|+e^{-4\sqrt n}.
\]
反向由 \(q_n V_n-n^2q_{n-1}U_n=J_n\sim(n!)^2/e\) 和 \(q_n=n!\exp(2\sqrt n+O(\log n))\) 得 \(A_n\gg n^{-C}e^{-4\sqrt n}\)。又
\[
 |\gamma-c|\le n A_n+O(e^{-4\sqrt n}),
\]
故 \(A_n\gg n^{-C'}(|\gamma-c|+e^{-4\sqrt n})\)。

抽屉原理给 \(K_n\ll A_n\)。由两端约束，在窗口内有一对相邻最短关系经传送不成比例。由[叉积估计](gamma_ein_hp_transition_zh.md)在这对 \(n,n+1\) 上有
\[
 M_{n+1}\ll n^2\rho_n\rho_{n+1}.
\]
确实传送矩阵的系数为 \(O(n^2)\)，叉积为本原整数法向量的非零整数倍。因 \(D_n\mid(n+1)D_{n+1}\) 且 \(q_{n+1}/q_n\sim n\)，故 \(R_N\gg n^{-2} A_{n+1}\)。结合 \(\sqrt{N+H_N}-\sqrt N=O(\sqrt N/(\log N)^{1/4})\) 得证。

## 不指定分数的极限

取固定 \(\tau>0,\ B_N=\lfloor e^{\tau\sqrt N}\rfloor\)，令
\[
 L_N=\min_{0\le a\le b\le B_N}R_N(a/b),\qquad
 E_N=\frac{-\log L_N}{\sqrt N}.
\]
若 \(\gamma\) 有理，则 \(E_N\to4\)。若 \(\gamma\) 无理，记其无理性指数为 \(\mu\in[2,\infty]\)，则
\[
 \limsup E_N=\min(4,\tau\mu),\qquad
 \liminf E_N=\min\left(4,\tau\left(1+\frac1{\mu-1}\right)\right).
\]
当 \(\mu=\infty\) 时分式取零。

证明如下。设 \(\Delta(B)\) 为分母至多 \(B\) 的最近有理距离。上面的一致公式说明
\[
 E_N=\min(4,-\log\Delta(B_N)/\sqrt N)+o(1).
\]
若常数无理，令 \(p_j/q_j^*\) 为其连分数收敛分数，简记 \(u=q_j^*,v=q_{j+1}^*\)。当 \(u\le B<v\) 时，收敛分数的误差与第二类最佳逼近性质给出
\[
 1/(B(u+v))<\Delta(B)<1/(uv).
\]
故 \(-\log\Delta(B)/\log B\) 的上极限为 \(1+\limsup\log v/\log u=\mu\)，由取 \(B=u\) 达到。下极限至少为 \(1+\liminf\log u/\log v\)。若 \(\mu>2\)，在 \(\log v/\log u\) 趋于上极限的子列取 \(B=\lfloor v/3\rfloor\)。任何不同于 \(p_j/u\) 的候选与它距离至少为 \(1/(Bu)\)，故最近者即该收敛分数，下极限达到。若 \(\mu=2\)，上下界已经相等。限制为 \(B_N\) 不影响结论，因为相邻对数比趋于 1，且 \(\Delta\) 单调，可在取上极限时向上取整、取下极限时向下取整。

特别取 \(\tau=1\)，有理时极限为 4，无理时下极限至多为 2。仍需独立证明排除极限 4。此公式用到了原逼近对 \(\gamma\) 的渐近式，无法仅凭等价变换排除有理分支。
