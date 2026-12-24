# 改变超几何权重时的刚性

取 \(p\ge5,\ h=(p-1)/2,\ \rho^h=p\)，并取 \(m_a\in\mathbb Z_p\)，其中 \(1\le a\le h,\ \sum_a m_a=1\)。定义
\[
 U=z\prod_a(U_a(z)/z)^{m_a},\qquad G=Z(cU)/c,\quad c\in\mathbb C_p^\times.
\]
若 G 在半径 \(p^{-1/h}\) 的闭圆盘收敛，则恰有一个权重为 1，其余为零。

## 缩放及约化

写 \(B=G(\rho x)/\rho,\ K=(D\log U)(\rho x),\ H=D\log B\)。有
\[
 K=\sum_a m_a K_a,\qquad H=K I(c\rho B)^2
\]
作为形式恒等式成立，其中 \(K_a\) 见[等权计算](gamma_quantum_productradius_zh.md)。K 在开单位圆盘上是解析单位，且 \(K-1\) 的系数赋值至少 \(1/h\)。

首先 B 在开单位圆盘没有非零零点。确实，由[射影方程](gamma_quantum_projective_zh.md)有
\[
 \mathcal B(K)=\mathcal B(H)+c\rho BH^2,\qquad
 \mathcal B(L)=\tfrac14(DL/L)^2-\tfrac12D(DL/L).
\]
左侧在开圆盘解析，B 的非零零点却会在右侧产生二阶极点。故 B 的系数整，且一次项为 1。复合 B 的形式逆，得 \(I(c\rho x)^2\) 系数整，所以 \(v_p(c)\ge0\)。这里使用第 n 项的中心二项式公式，取 \(n=p^k\) 即可。若严格大于零，则 \(I(c\rho B)\) 在闭圆盘收敛，从而 K 在闭圆盘亚纯。这和[数位障碍](gamma_quantum_digitbarrier_zh.md)矛盾。该障碍的证明只用权重 p 整且至少一个为单位。

令 \(P=\bar B\)，这是一次项为 1 的多项式。由 \(\bar H=1\) 得 \(DP=P\)，故 \(\deg P\equiv1\bmod p\)。设 \(L(y)=\sum_{k\ge0}y^{p^k}\)，\(M=\sum_a\bar m_a(-a^2)\)。取 H 的第一层系数得到
\[
 \overline{(H-1)/\rho}=2L(\bar c P)-2M L(x).
\]
这是因为只有数位和 1 的项存留。左边是有理函数，写成 \((DB-B)/(\rho B)\) 即知。故 \(T=L(\bar c P)-M L(x)\) 为有理函数，且 \(T-T^p=\bar cP-Mx\)。若右侧非常数，则 T 只能是多项式，右侧次数须被 p 整除，与 P 的次数条件矛盾。因此 \(P=x,\ \bar c=M\in\mathbb F_p^\times\)。
## 极限给出全部矩

取 \(\omega\in\mathbb Z_p^\times\) 为 \(\bar c\) 的 Teichmüller 代表。令 \(Q=cB/(\omega x)\)，则 \(\|Q-1\|<1\)。形式级数
\[
 R=\log(B/x)-g(c\rho B)+g(\omega\rho x)
\]
的系数有界。第一项由对数级数即得。后两项按 n 配对，每一对为
\(-B_n\omega^n x^n (Q^n-1)/n\)，其中 \(B_n=[x^n](1-I(\rho x)^{-2})\)。由
\[
 (Q^n-1)/n=\sum_{j=1}^n\binom{n-1}{j-1}(Q-1)^j/j
\]
知范数关于 n 一致有界。故对固定正整数 n，\(DR\) 的第 \(np^k\) 项在 k 趋于无穷时趋零。

由定义 \(DR=K-I(\omega\rho x)^{-2}\)。分别应用[系数同余 (1)、(2)](gamma_quantum_productradius_zh.md)，得到
\[
 \left(\sum_a m_a\omega_a^n-\omega^n\right)
 \lim_k B_{np^k}=0.
\]
依次取 \(n=1+p+\cdots+p^{d-1}\)，\(1\le d\le h\)。这时极限赋值为 \(d/h\)，故
\(\sum_a m_a\omega_a^d=\omega^d\)。当 \(d=h\) 时利用权重和为 1，知 \(\omega^h=(-1)^h\)，所以 \(\omega\) 等于某一个 \(\omega_a\)。全部矩的 Vandermonde 矩阵可逆，故权重只能集中在该参数。反过来这样的权重按[单参数构造](gamma_quantum_allp_zh.md)可选取一个过收敛缩放。
