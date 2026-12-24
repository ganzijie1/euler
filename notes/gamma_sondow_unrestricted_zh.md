# 一整段整数系数的统一正积分表示

设 \(S_N=\sqrt N\log N\)。给定固定常数 \(A>0\)，每个整数 \(0<|C|\le e^{A S_N}\) 都有双次数至多 \(N\)、开正方形内严格为正、全部对数消去的整系数分子，积分满足
\[
 0<I=C\gamma-R\le \exp(-(1+o(1))S_N),\qquad D_N R\in\mathbb Z.
\]
误差关于 \(C\) 一致。如果 \(\log\prod_{p\mid C,\ p>\sqrt N}p=o(\sqrt N)\)，则该质量下最小积分的负对数为 \((1+o(1))S_N\)，例如 \(C\) 可以取任意满足大小条件的二进幂。

## 改变原点消失阶

取正整数 \(b>2A+2\)，把[短下标提升](gamma_sondow_shortlift_zh.md)中的 \(2h\) 改为 \(bh\)。整数提升中 \(s=bh+1\)，次数仍至多 \(h^2+O_b(h^{3/2})\)。有分母的部分在 \(d\le h/(b+1)\) 时直接提升。在 \(d>h/(b+1)\) 时，将大素数 \(J>h\) 乘以 \(a\le b+1\)，取 \(a\) 为不小于 \((bh+1)/J\) 的最小不被分母素数整除的整数。这样 \(j=aJ=O_b(h)=O_b(d)\)。原证明的因子对计数及等差数列选择仍然有效，因其中只用到 \(j=O_b(d)\)、\(J>d\) 和分母素数不整除 \(j\)。其余的次数与高度估计中仅常数依赖 \(b\)。

先将所得 \(F_0\) 乘以 \(C\)。依[质量一的渐近常数](gamma_sondow_massonesharp_zh.md)，取
\[
 Y=C R_0(t)F_k+2|C|B t^{bh}v^k,\qquad
 k=\lfloor h^2/\log h\rfloor,\quad
 h=\lfloor(1-1/\sqrt{\log N})\sqrt N\rfloor ,
\]
其中 \(R_0=W_0/t,\ \|R_0\|_1<B=e^{O_b(h)}\)。该正分子的积分至多
\[
 4|C|B\operatorname{Beta}(bh+1,k)
 \le \exp((2A-b+o(1))h\log h).
\]
舍入在乘以 \(C\) 之后进行，所以误差与 \(C\) 无关。低次部分依旧用非负核，高次部分的外因子满足 \(t^{bh}\le t^{2h}\)。次数比前篇多 \(O_b(h)\) 或 \(O_b(h^{3/2})\)，在预留范围内。得到所述上界。

反向如果角点消失阶超过 \((1+\delta)\sqrt N\)，则由[单位根筛](gamma_sondow_massbarrier_zh.md)，所有 \(\sqrt N<p<(1+\delta)\sqrt N\) 的素数都必须整除 \(C\)，与大素因子条件和素数定理矛盾。由前篇的 Markov 估计即得相应下界。

## 可指定的全部有理项

令 \(0<\delta<1\)。若 \(D_Na\in\mathbb Z\)，且
\[
 C\gamma-a\ge e^{-(1-\delta)S_N},
\]
则充分大的次数上，存在上述正积分恰等于 \(C\gamma-a\)。事实上 \(R-a\ge\tfrac12 e^{-(1-\delta)S_N}\)，可用[纯对角修正](gamma_sondow_diagonalsmall_zh.md)实现。该结论对 \(a\) 的大小没有要求。

取任意 \(0<\sigma<1\)。于是 \(\gamma\) 无理，当且仅当无穷多个 \(N\) 上有整系数、消去所有对数的正积分，满足
\[
 I=C\gamma-a,\qquad C,a\in\mathbb Z,\quad
 |C|\le e^{\sigma S_N},\qquad
 e^{-\sigma S_N}\le I\le 3e^{-\sigma S_N}.
\]
若 \(\gamma\) 有理，正值有固定下界。若 \(\gamma\) 无理，取相邻连分数收敛分母 \(q_j,q_{j+1}\)。令 \(N\) 为满足 \(e^{\sigma S_N}\ge q_{j+1}+q_j\) 的最小整数。因 \(S_N-S_{N-1}\to0\)，有
\[
 e^{-\sigma S_N}\le\frac1{q_{j+1}+q_j}
 < |q_j\gamma-p_j|<\frac1{q_{j+1}}<3e^{-\sigma S_N}.
\]
按正号选取 \(C=\pm q_j,\ a=\pm p_j\)。用上面的有理项实现结论，取 \(\delta<1-\sigma\)，即得所需积分。

这个判据中，正分子的存在性已经由系数和目标值的大小保证。独立证明这些小整数线性式无穷多次存在，仍是关键。
