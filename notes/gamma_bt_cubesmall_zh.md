# 小系数辅助多项式和例外下标

固定 \(L\)，任取 \(0<\epsilon<1\)，沿用[窗口下界](gamma_bt_cubeheight_zh.md)的 \(u_d,U\)。对区间 \(T\le d\le2T\)，除至多 \(O_{L,\epsilon}(T^{1-\epsilon}\log T)\) 个下标外，所有非零整向量满足
\[
 \max_{j\le L}|b_j|\le e^{d^{3-\epsilon}}
 \quad\Longrightarrow\quad
 \left|\sum_{j=0}^L b_j(u_{d+j}-U)\right|\ge e^{-C_{L,\epsilon} d^{3-\epsilon}} .
\]
对这些下标，归一化后分母乘误差仍趋于无穷。

## 小系数解

用[消失阶上界](gamma_bt_cubecontact_zh.md)给出的常数 \(K_r\)，使多项式系数次数至多 \(m\) 的非零组合 \(A+\sum_{j<r}A_jg_j\) 阶至多 \(K_r(m+1)\)。取 \(r=L+2\)。以下所有常数允许依赖 \(r\)。

给定 \(h\ge2\) 和固定 \(R>2r+2\)，存在次数在 \([Rh/2,Rh]\) 内的整数多项式 \(Q\)，使每个 \(Qg_j\) 的前 \(h\) 个负次项消失，且 \(Q\) 和多项式部分 \(P_j\) 清分母后的对数高度为 \(O_R(h\log h)\)。事实上，先仅使用该次数区间内的单项式，未知量个数 \(m>rh\)，且 \(m-rh\gg h\)。按前篇同时清分母，方程系数绝对值至多 \(B=\exp(O_R(h\log h))\)。将 \(\{0,\ldots,H\}^m\) 映入至多 \((2mBH+1)^{rh}\) 种像，取 \(H=(3mB)^{\lceil rh/(m-rh)\rceil+1}\)，两点相减即得非零解。再清一次多项式部分的分母保留同阶界。

## 递增次数保证独立性

逐个选取 \(r\) 组解。若已有 \(s<r\) 行在 \(\mathbb Q(X)\) 上独立且次数至多 \(D\)，由子式可选非零正交列 \(A=(A_j)\)，次数至多 \(sD\)。初始 \(s=0\) 时取任意非零常数列。若下一行仍被消去，则
\[
 \deg_\infty(Q\sum_j A_jg_j)\le sD-h-1.
\]
但左侧至少为 \(\deg Q-K_r(sD+1)\)。所以只需把下一步的固定 \(R\) 取到满足 \(Rh/2>K_r(sD+1)+sD\)，就得到独立的新行。因 \(r\) 固定，所有次数仍为 \(O_r(h)\)。

所得整系数行列式 \(\Delta_h(X)\ne0\) 的对数高度为 \(O_r(h\log h)\)。除去零根后，其常数项是非零整数，被所有互异整数根的乘积整除，因而
\[
 \#\{T\le d\le2T:\Delta_h(2^d)=0\}\ll_r h\log h/T.
\]

## 代入

取 \(h=\lceil 40 T^{2-\epsilon}\rceil\)。当 \(n=2^d\) 且行列式非零时，Binet 余项估计给出
\[
 |Q(n) f_j(n)-P_j(n)|\le e^{O_r(h\log h)} n^{-h-1},\qquad
 |Q(n)|\le e^{O_r(h\log h)} n^{O_r(h)}.
\]
权重换到 \(f_j\) 后至多 \(O_L(d)e^{d^{3-\epsilon}}\)，故乘余项后趋零。选使整数组合非零的行，即得开头的结论。例外集仅指这个证明未覆盖的下标。
