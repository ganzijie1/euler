# 平方模数下的相容余数

取[原始阶梯](gamma_quantum_stair_zh.md)的 \(M_j=(j!)^2/h!\) 和[单项](gamma_quantum_single_zh.md) \(b_j\)。给定[相容余数](gamma_quantum_residue_zh.md) \(\sigma\)。有
\[
 \operatorname{dist}(t b_j^2,\sigma_{M_j^2} b_j^2+M_j^2\mathbb Z)
   =o(M_j^2j^{-76})
 \quad\Longleftrightarrow\quad
 t\in\mathbb Z,\quad \sigma=t.
\]
右边第二项指每个模数下的指定余数都等于 t 的约化。

## 最近代表与同余

选取最近代表 \(z_j\)。将其代入[七项平方关系](gamma_quantum_singlesquare_zh.md)，所得整数被连续七个 \(M_{j+i}^2\) 的最大公因数 g 整除。记 \(d_i=h(j+i)-h(j)\)。因
\[
 M_{j+i}^2=M_j^2\prod_{s=1}^i(j+s)^4\Big/
   \prod_{s=1}^{h(j+i)-h(j)}(h(j)+s)^2,
\]
每个 \(M_{j+i}^2/g\) 都整除
\[
 P_i=\prod_{s=1}^i(j+s)^4\prod_{s=d_i+1}^{d_6}(h(j)+s)^2.
\]
确实在任一素数处，与最小赋值下标比较，向右最多增加前一乘积的赋值，向左最多增加后一乘积的赋值。由 \(d_6-d_i\le6-i\)，有 \(P_i=O(j^{4i+2(6-i)})=O(j^{24})\)。于是关系的绝对值为 \(o(g)\)。得到固定有理对称矩阵 R 使 \(z_j=X_j^\top R X_j\)。

令 \(E=e_2e_2^\top\)，用六项恢复矩阵。存在正整数 \(D_j\le j^{O(1)}\)，使
\[
 D_j H_j^\top(R-\sigma_{M_j^2} E)H_j\in M_j^2\mathbb Z^{3\times3}.
\]
因为六个二次型的逆变换分母可由固定多项式控制，将代表统一为 \(\sigma_{M_j^2}\) 时六个输入余量都被 g 整除，再乘 \(M_j^2/g\) 即可。

## 在每个素数处去掉两项

用[整格描述](gamma_quantum_stableplane_zh.md)中的向量
\[
 (-T_j,1,0)^\top,\quad M_j(1,0,0)^\top,\quad M_j(-C_j,0,1)^\top .
\]
第一向量分别和后两个作双线性配对得
\[
 D_j(R_{12}-T_jR_{11})\in M_j\mathbb Z,\qquad
 D_j(R_{23}-T_jR_{13}-C_j(R_{12}-T_jR_{11}))\in M_j\mathbb Z .
\]
对固定素数 p，\(v_p(M_j)\ge v_p(j!)\) 线性增长，\(v_p(D_j)\) 及 \(C_j\) 的分母赋值均为 \(O_p(\log j)\)。故在所有素数处同时有
\[
 R_{12}=\mathcal T R_{11},\qquad R_{23}=\mathcal T R_{13},
\]
其中 \(\mathcal T\) 为交错阶乘和的相容余数。由[相容余数的唯一性](gamma_quantum_residue_zh.md)，四个系数全为零。余下 \(R=R_{22}E+R_{33}e_3e_3^\top\)。

## 两个实方向

写 \(w=(-f,e^{-1},1)^\top,\ v=(-g_0,1,0)^\top\)，这里 \(g_0=eE_1(1)\)。令 \(S=R-tE\)。由六项恢复得 \(\|H_j^\top S H_j\|\le j^{O(1)}M_j^2\)。作用在 \(H_j^{-1}w,H_j^{-1}v\) 上得到
\[
 |w^\top S v|\le j^{O(1)}M_jY_j/A_j^2\to0,\qquad
 |w^\top S w|\le j^{O(1)}M_j^2/A_j^4\to0,
\]
因为 \(M_j/A_j\le2j+1,\ Y_j=A_j\exp(-2\sqrt{s_j})\)。故 \(R_{22}=t,\ R_{33}=0\)。由 \(z_j=t b_j^2\) 和 \(b_j\equiv1\bmod j\) 得 t 为整数。对固定 q，取充分大的 q 的倍数 j，便有 \(q\mid M_j^2\) 且 \(b_j^2\equiv1\bmod q\)，得 \(\sigma_q=t\bmod q\)。反向显然。

若欧拉常数有理，一次逼近乘 \(b_j\) 后实数误差确实满足这里的要求。然而在模 \(M_j^2\) 下，相容余数这一项没有保证。此结果给出这种提升所缺少的精确局部条件。
