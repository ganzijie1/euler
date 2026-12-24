# 二阶对数矩中的平方分母及消去方法

沿用[指数精度构造](gamma_period_log_explift_zh.md)，取初始项 \(Bz^m\)。记 \(H_j^{(2)}=\sum_{i=1}^j i^{-2},\ T_j=H_j^2-H_j^{(2)}\)，
\[
 C=\sum u_j H_j,\quad R=\sum (u_jT_j+v_jH_j).
\]
其中 \(C\) 是整数。对 \(\Gamma\) 函数求导两次给出
\[
 \int G(t)(\log t+\gamma)e^{-t}dt
 =B\zeta(2)+R-C\gamma.
\]
指数构造的前 \(K\) 阶矩允许进一步改写。由于 \(\int G\,d\mu=A-B\gamma\)，该式与一阶线性式联用可消去 \(\gamma\)。

## 原修正项的分母

设素数 \(p\ge K,\ p^2>n,\ p\le m\)，\(r=\lfloor m/p\rfloor\)。模 \(p\) 有
\[
 p H_j\equiv H_{\lfloor j/p\rfloor},\quad
 p^2 T_j\equiv T_{\lfloor j/p\rfloor}.
\]
原构造在这个素数只选择跨越 \(rp\) 的 \(K\) 个差分列。其余各列或者系数被 \(p\) 整除，或者支撑内不跨越 \(p\) 的倍数而总和为零。设被选中列在 \(rp\) 及以上的总贡献为 \(w\)。由 \(C\) 整数得
\[
 B H_r+w/r\equiv0,\quad
 p^2 R\equiv B T_r+2wH_{r-1}/r
 \equiv -B(H_{r-1}^2+H_{r-1}^{(2)})\pmod p .
\]
因此只要 \(B\) 固定且非零，\(2\le r\le 48\) 时对充分大的 \(n\) 这些平方分母都保留。特别地 \(m/3<p\le m/2\) 时剩余为 \(-2B\)。这是待复核的推导。

## 允许跨越两个不同倍数

在 \(r\ge2\) 时同时用跨越 \(rp\) 与 \((r-1)p\) 的两套列。它们均长 \(K\)，最低下标至少 \(m/3-K\)。两套矩阵各自模 \(p\) 可逆，可把前 \(K\) 项需要消去的向量任意分成两部分。只须分配对应于常数项的两份贡献 \(x=w_1/r,\ y=w_2/(r-1)\) 使
\[
 x+y=-B H_r,\qquad
 2H_{r-1}x+2H_{r-2}y=-B T_r.
\]
行列式为 \(-2/(r-1)\)，可逆。其他坐标任意分配。\(r=1\) 的平方分母原已消去。新增列也按原法在各个素数处单独指定再合并，故系数高度估计不变。修正支撑最低下标至少 \(0.15n\)，此处投影误差 \(O(e^{-0.20n})\) 仍足够。

设 \(D_s=\operatorname{lcm}(1,\ldots,s)\)。对充分大 \(n\)，\(p\ge K\) 即有 \(p^2>n\)。修正后 \(R\) 的分母整除
\[
 D_n\prod_{p<K}p^{\lfloor\log_p n\rfloor}.
\]
未消去的一次分母依然使通用上界大于已得精度所能承受的范围。

## 再消去较大的单次素数

取 \(h=\lfloor0.09n\rfloor\)。按从大到小的顺序处理 \(h<p\le n\) 内的素数。在 \(Q\) 中加整数倍的
\[
 U_{p,k}\longleftrightarrow z^{p-k}(1-z)^k,\qquad k=\lfloor p/2\rfloor.
\]
其积分为零，对 \(R\) 的贡献为 \(-1/(k\binom pk)\)，分母整除 \(D_p\)，恰含一次 \(p\)。因此可选乘数绝对值至多 \(p\)，去掉分母中这个 \(p\)，且不影响已处理素数。因 \(k>K\)，前 \(K\) 个矩完全保持。由[基本块](gamma_laguerre_lattice_zh.md)的带权范数界，附加带对数权的绝对误差总量至多 \(\exp((-0.09\log(2)/2+o(1))n)\)。

若 \(A=B\gamma\) 为固定整数且 \(B\ne0\)，则最终有
\[
 |B\zeta(2)+R-C\gamma|\ll e^{-0.025n},\qquad
 \operatorname{den}R\mid
 \prod_{p\le h}p^{\lfloor\log_p n\rfloor}
 \prod_{p<K}p^{\lfloor\log_p n\rfloor}.
\]
这里原构造的 \(L^1\) 误差改成带 \(1+|\log t|\) 的积分仍然成立。投影的平方均值界应用柯西不等式时只多一个 \(O(\log n)\) 因子，取整和增补同样使用基本块带权范数界。每步指数都有严格余量。

上述共同分母的对数按素数定理为 \((0.10+o(1))n\)，超过得到的精度。事实上对任意实数都可以按这个共同分母四舍五入，获得更好的精度。因而仅用此分母及误差不足以与 \(\zeta(2)\) 的无理性冲突。

[同余求解器](../check_gamma_period_log_explift.py)的可选参数 second 使用第二组列消去平方分母。取 \(m=60,100,160,250,\ K=\lfloor m/50\rfloor,B=1\)，分别检验 \(13,19,30,45\) 个满足 \(p\ge K,\ p^2>2m,\ p\le m\) 的素数，修正后 \(\sum u_j T_j\) 的最简分母均无这些平方因子。

## 再补充一行有限域条件

可将上面的 \(p<K\) 平方因子处理到只余 \(p\le\sqrt n\)。取 \(\sqrt n<p<K\)。采用[小素数的行满秩论证](gamma_period_log_explift_zh.md)，此时 \(q=p,\ J=\lfloor m/2\rfloor-K\)。在乘以 \(p\) 的 \(K\) 行下增加一行 \(p^2\sum u_jT_j\)，目标是使其模 \(p\) 为零。

在 \(y^l\) 这列，新行系数为
\[
 p^2\sum_{j=0}^l(-1)^j\binom lj T_j
 =2p^2 H_{l-1}/l\quad(l\ge1).
\]
事实上将 \(\sum_j(-1)^j\binom lj \binom{s+j}j=(-1)^l\binom sl\) 在 \(s=0\) 求二阶导数即可。

若新行依赖前面的行，则对 \(l=pt\in[K,m]\)，原来的差分证明给出
\[
 2H_{t-1}/t=P(t)+\sum_{0\le u<K/p}c_u/(t-u)
\]
在有限域中逐点成立，其中 \(\deg P<d=\lceil J/p\rceil\)。将右边乘 \(t/2\) 记为 \(F(t)\)。由连续点相减得到
\[
 F(t+1)-F(t)=1/t .
\]
左边的分母根包含于 \(-1,0,\ldots,\lceil K/p\rceil-1\)，且均至多一次。清分母后次数至多 \(d+\lceil K/p\rceil+1\)，可用点数至少 \((m-K)/p-2\)，足以迫使有理函数恒等。此时将 \(t\) 逐次平移 \(0,\ldots,p-1\) 并相加，左边望远镜消失，右边在零点有单极点，矛盾。

新方程也可用逐列模数处理，因为所用列都有 \(K>p\)，区间内含 \(p\) 倍数。由此平方因子残留的额外对数成本为 \(O(\sqrt n\log n)\)。
