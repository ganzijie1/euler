# 逐阶限制系数时的纯整数判据

取[伴随矩阵](gamma_quantum_dualrec_zh.md) \(H_j\)，其三行记为 \(A_j,B_j,D_j\)。则以下条件等价。
1. 欧拉常数无理。
2. 对任意充分大的 N，存在某个有限 K 和整数列 \(v_j\in\mathbb Z^3\)，满足
\[
 \sum_{j=N}^K B_jv_j=1,\qquad
 \|v_j\|_\infty\le 1000j^5\quad (N\le j<K),\qquad
 \|v_K\|_\infty\le4^K e^{-\sqrt K}.
\]
3. 第二项对任意大的 N 成立。

若 \(\gamma\) 有理，由[快速行判据](gamma_quantum_fastrow_zh.md)，对 \(g=eE_1(1)\) 有
\[
 \|g\|_{\mathbb Z}\le 3000 C\sum_{j\ge N} j^5 4^{-j}+3C e^{-\sqrt K}
\]
一旦第三项成立。右侧趋零，违反 \(0<g<1\)。

## 从无理性得到短系数

记 \(L(a,b,d)=a+gb+\gamma d\)。第一步，在第 N 阶列格中选
\[
 y=(a,1,d)^\top,\qquad
 d=M_N t,\quad a=-T_N-C_N d+M_N s,\quad t,s\in\mathbb Z .
\]
这里 \(M_N=N!N,\ T_N=\sum_{l<2N}(-1)^l l!,\ C_N=2H_N+H_{N-1}\)。由[精确基](gamma_quantum_exactbasis_zh.md)及 \(H_N^{-1}=-F_N(1)/M_N\)，这保证 \(y=H_N u,\ u\in\mathbb Z^3\)。若 \(\gamma\) 无理，因 \(\gamma-C_N\) 无理，
\[
 L(y)=g-T_N+M_N((\gamma-C_N)t+s)
\]
可任意接近零。令其绝对值小于非零行 \(L H_N\) 的最大元素绝对值。

第二步，在第 N 阶取实列 \(w_N\)，只用一个坐标使 \(\|w_N\|_\infty\le1\) 且 \(L H_N w_N=L(y)\)。剩下 \(z=y-H_Nw_N\) 位于 L 的核中。令 \(z=(a',b',d')^\top\)，由[三个尺度](gamma_quantum_balancedbasis_zh.md)中的记号，
\[
 F_K(1)z=X U L(z)+Y V(b'-d'/e)+ZW d' .
\]
因为 \(Y/M_K=\binom{2K-1}{K-1}e^{-2\sqrt{s_K}}/K\)，且 \(2\sqrt{s_K}\ge\sqrt{2K}\)，所以
\[
 \|H_K^{-1} z\|_\infty=o(4^K e^{-\sqrt K})
\]
则对充分大 K 成立。

第三步，把两端的实数解 \(w_N,w_K=H_K^{-1}z\) 和中间的零列改成整数解。由
\(H_{j+1}=H_j P(j)/j^2\)，相邻块
\[
 (P(j)t_j,-j^2t_j)
\]
在总和中为零。它们生成全部实核，因为能从右向左逐项消去。将实数解与整数特解 \((u,0,\ldots,0)\) 的差写为这些块之和，对每个 \(t_j\) 的每个坐标取最近整数。由[显式 P](gamma_quantum_primitive_zh.md)知每列的改动为 \(O(j^5)\)。

由多项式的显式系数，每列改动不超过 \(100j^5\)。因此 K 充分大时也满足末项约束。
