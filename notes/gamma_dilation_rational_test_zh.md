# 用纯有理数判断联合取整所需的斜率

设 \(b=2^k\ge2\)。将
\[
 \frac{1-X}{-\log X}=\int_0^1 X^t\,dt=1-\sum_{j\ge1}g_j(1-X)^j
\]
在 1 处展开。\(g_j=\int_0^1(-1)^{j-1}\binom tj\,dt\) 为递减正有理数。记
\[
 R_r(n)=H_{n-1}+\sum_{j=1}^{r-1}g_j\mathrm B(n,j),
 \quad C_r=(k+1)R_r(b)-kR_r(2b).
\]
这是[联合取整](gamma_dilation_joint_rounding_zh.md)中单位投影的理想调和数值。由[调和数积分](gamma_integer_closure_zh.md)或逐项积分，
\[
 \gamma-C_r=\sum_{j\ge r}g_j\big((k+1)\mathrm B(b,j)-k\mathrm B(2b,j)\big).
\]
右端每项严格为正。设 \(T_r=g_r((k+1)\mathrm B(b,r)-k\mathrm B(2b,r))\)。则
\[
 0<\gamma-C_r-T_r<
 (k+1)g_{r+1}\mathrm B(b-1,r+1)=:D_r .
\]
最后一步将全部 Beta 积分按等比级数求和。因 \(\mathrm B(2b,r)\le\mathrm B(b,r)/2\)，有 \(D_r/T_r\le 2r/(b-1)\)。

给定正整数 \(S\) 和整数 \(A\)，在 \(A/S\notin[C_r+T_r,C_r+T_r+D_r]\) 时，纯有理数
\[
 |S(C_r+T_r)-A|+S D_r
\]
是 \(|S\gamma-A|\) 的上界，且后者非零。特别地，若 \(0\le SC_r-A\le S T_r\)，则 \(0<S\gamma-A<S(2T_r+D_r)\)。

可以用连分数在给定分母范围内寻找这样的整数对。若 \(\gamma=p/q\) 既约且给定分母范围不小于 \(q\)，则在 \(C_r\) 上方最靠近它的有理数可能始终为 \(p/q\)，这个点会落在无法区分的短区间内。计算判据本身没有排除该情形。
