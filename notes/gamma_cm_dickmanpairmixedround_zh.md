# 四舍入误差可以压到一个整数步长

取 \(\lambda>16,\ M=\lceil\lambda a\rceil\)，沿用[最小权重](gamma_cm_dickmanpairmixedadditive_zh.md)的全部记号。设固定的有理数 \(\rho\ne\gamma\)，置
\[
 R=\frac{|\gamma-\rho|}{S_a}.
\]
则充分大时
\[
 \lceil R\rceil\le H_a(\rho)\le\lceil R\rceil+1.
\]
如果给定 \(\delta>0\)，在 \(\lceil R\rceil-R\ge\delta\) 的下标上甚至有 \(H_a(\rho)=\lceil R\rceil\) 最终成立。前提 \(\rho\ne\gamma\) 可对 \(0,1\) 直接确认。

## 选取截断点

取 \(H=\lceil R\rceil+1\)，或在满足上述间距时取 \(H=\lceil R\rceil\)，故 \(H-R\) 有固定正下界和上界。记 \(s=\operatorname{sgn}(\gamma-\rho)\)，
\[
 T_n=\sum_i\sum_{d=n}^M E_d(b_i).
\]
取最小的 \(n\ge a\) 使 \(H T_n\le(H-R)S_a\)。由[正积分估计](gamma_cm_dickmanpairmixedconstant_zh.md)，
\[
 n/a\longrightarrow4,\qquad H T_n=(1+o(1))(H-R)S_a .
\]
事实上 \(\log H\sim2\sqrt a,\ \log S_a\sim-2\sqrt a\)，对 \(n\) 为 \(4a\) 附近的固定比例有 \(\log T_n\sim-2\sqrt n\)，且相邻尾和的比值趋于 1。

前段 \(a\le d<n\) 的每个整数权重取 \(sH\)。剩余应由尾段提供的误差为
\[
 \gamma-\rho-sH(S_a-T_n)=o(H T_n).
\]

## 尾段的实权重

总目标先取 \(S_1=1,\ S_2=S_3=0\)。令 \(C_i\) 为目标减去前段在该尺度的 \(V\) 输出，故
\[
 |C_i|\le H\exp(2\sqrt{b_i n}+O(\log n)).
\]
在第一尺度的 \(n\le d\le2n\) 上给相同实权重 \(h\)。在三个尺度的 \(m=3n\) 处分别给
\[
 g_i=\frac{C_i-\mathbf1_{i=1}h\sum_{d=n}^{2n}V_d(1)}{V_m(b_i)} .
\]
于是总 \(V\) 输出恰好满足要求。在尾段的实误差中，不含 \(h\) 的部分至多
\[
 \sum_i |C_i|E_m(b_i)/V_m(b_i)=o(H T_n).
\]
而 \(h\) 的系数为
\[
 \sum_{d=n}^{2n} E_d(1)
 - E_m(1)\sum_{d=n}^{2n}V_d(1)/V_m(1)
 \sim T_n .
\]
因此可取 \(h=o(H)\) 精确达到所需误差，此时 \(g_i=o(H)\)。所有实权重的有理输出恰为 \(-\rho\)。

## 前段固定后的局部条件

尾段令 \(X_i=(C_i+c_i z)/b_i,\ c=(1,-2,1)\)。在 \(z=0\) 处，\(X_i\) 是 \(\mathbf1_{i=1}\) 减去前段的 \(P_d(b_i)\) 整数组合。其分母整除 \((n-1)!\)。给任意 \(M_0\ge n+1\)，在 \([n,M_0]\) 的[初值格](gamma_cm_dickmanpairmixedtriple_zh.md)中，它是某个整数行的第一坐标。事实上在 \(p\nmid b_i\) 处第一坐标的完整投影为 \(((M_0-1)!)^{-1}\mathbb Z_p\)，对应于局部条件中可自由选第二坐标。这个证明对 \(b_i=1,\ p=2\) 也适用。在 \(p=2,\ b_i=2,4\) 时 \(P_d(b_i)\equiv d\bmod2\)，因为 \(b_i^{j-1}/(j-1)!\) 在 \(j\ge2\) 时必为偶数，故相邻两行至少一项是单位。于是所有局部第一坐标投影均满足要求，有理数的秩一格给出全局解。

## 尾段整数化

选固定 \(0<\epsilon<1\)，使 \(4(4+\epsilon)<\lambda\)，并取 \(M_0=\lceil(4+\epsilon)n\rceil\)。使用[四行增量](gamma_cm_dickmanpairmixedfourcut_zh.md)，将其中起点 \(a'\) 取为 \(n\)，\(J=M_0-1-\lceil\epsilon n/20\rceil,\ N=M_0-1+n-J\)（\(N\) 对应原文的插值阶数）。则 \(3N-M_0<-(1+\epsilon/2)n\)，故增量对 \(\mathcal L\) 的改变为 \(o(1/n!)\)，对坐标的改变为 \(e^{-c n\log n}\) 以内。从上一节的尾段整数特解出发，可逼近任意实投影，尤其是刚才得到的尾段投影。

在 \(n,n+1\) 处微调实权重以匹配舍入后的投影，再作[核舍入和两次修正](gamma_cm_dickmanpairmixedadditive_zh.md)。改变 \(B_d\) 的总量至多 \(O(4^n/n!)\)，因为只改尾段且核舍入每处只改 \(O(n)\)。修正时前段完全不动。总有理项仍满足 \(M!U\in\mathbb Z\)，因为全体 \(V\) 输出之和为 1。尾段高度最后至多 \(o(H)+O(n^2)<H\)。故达到所选整数上界。

## 对两个固定整数问题的推论

记 \(N_a=H_a(0),\,P_a=H_a(1)\)。对固定整数 \(0<p<q\)，
\[
 (q-p)N_a-pP_a=\frac{q\gamma-p}{S_a}+O(q).
\]
若 \(\gamma=p/q\)，则左边对充分大 \(a\) 在 \((-2p,2(q-p))\) 内，若不等则绝对值趋于无穷。这给出只涉及两组整数优化的等价判据。没有证明左边对每个 \(p,q\) 均无界。
