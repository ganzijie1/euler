# Binet–Padé 修正的精确二次幂分母

设 \(r,N\ge1\)。沿用[交叉项恒等式](gamma_pade_all_blocks_zh.md)记号，有
\[
 F_r(N)\equiv
 \begin{cases}
 H_r/2&N\text{ 为奇数},\\
 -H_r/2&N\text{ 为偶数}
 \end{cases}
 \pmod{\mathbb Z_2}.
\]
因 \(1,\ldots,r\) 中最大的二次幂仅有一个倍数，故
\[
 v_2(F_r(N))=-1-\lfloor\log_2 r\rfloor .
\]

取 \(V_j=(-1)^{j-1}/(4j)\)，则 \(U_j-V_j\in\frac12\mathbb Z_2\)。为此只需 \(v_2(B_{2j}-1/2)\ge v_2(j)\)。在[幂和展开](gamma_pade_legendre_zh.md)中取 \(b=2j\)。归一化幂和的相邻差除以 \(b\)，一次项的赋值至少为 \(-1\)，对于 \(i\ge2\) 有 \(i-2-v_2(i)\ge-1\)，得到所需界。

记 \(T_i(t)=R_i(-t)\)，其中 \(R_i\) 为移位 Legendre 多项式，常数项取 1。按稀疏模型，
\[
 4\mathcal V(T_i T_j)=\frac{\delta_{ij}}{2i+1}.
\]
在原矩下，\(4\mathcal U(T_iT_j)\) 的任意有限方阵 \(0\le i,j<r\) 因此模 2 为单位阵。以 \(T_r\) 加低阶线性组合构造原正交多项式 \(Q\)，低阶系数全在 \(2\mathbb Z_2\)。由于 \(R_i\) 的每个非常数项系数都含中心二项式 \(\binom{2j}j\)，故 \(Q(t)\equiv T_r(t)\equiv1\bmod 2\)。由此交叉项恒等式中的差商系数全部为偶数，\((\mathcal U-\mathcal V)\) 作用后属于 \(\mathbb Z_2\)，且两次求值都是单位。

模型修正为 \(S(X)/(4R_r(X))\)，其中 \(X=N^2\)。若 \(N\) 为偶数，由[导数公式](gamma_pade_all_blocks_zh.md)可知 \(S(X)/R_r(X)\equiv-2H_r\bmod4\)，因为 \(2i-v_2(i)\ge2\) 对每个正整数 \(i\) 成立。奇数时 \(1-X\) 被 4 整除，用反射得到另一符号。

[整数核对](check_gamma_pade_all_blocks.py)覆盖 \(1\le r\le36,1\le N\le20\)。
