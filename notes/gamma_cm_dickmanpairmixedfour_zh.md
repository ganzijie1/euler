# 同时指定单位系数及阶乘级误差的区间阈值

固定 \(0<\epsilon<1,\ b=(1,2,4)\)。沿用[三尺度](gamma_cm_dickmanpairmixedthreshold_zh.md)记号，要求
\[
 T=1,\quad S_2+2S_3=0,\qquad |\gamma+U|\le 1/a!,\qquad
 U=\sum_{i,d}w_{id} A_d(b_i),\quad a\le d\le M.
\]
对权重为整数且高度至多 \(e^{O(a)}\) 的情形有以下结论。

* 若 \(M=\lceil(4+\epsilon)a\rceil\)，则充分大 a 时可以实现[完整网格](gamma_cm_dickmanpairmixedgrid_zh.md)的全部目标，权重高度 \(O(a^2)\)。
* 若 \(M\le (4-\epsilon)a\)，则不能在每个充分大的 a 上都满足要求。该结论允许在某些孤立下标上有解。

## 上界

取 \(a'=\lceil(1+\epsilon/16)a\rceil,\ k=a',\ n=\lfloor(1+\epsilon/8)a\rfloor\)，按[混合逼近引理](gamma_cm_dickmanpairmixedtwo_zh.md)取 J 和四行，记 \(B=J!n!\)。充分大 a 时 \(J+n\le M-1+a'\)。取 D 为
\(\gcd((M-1)!,B/a'!)\) 的奇数部分，故 \(\log D=\log B-\log(a'!)+O(a)\)，由二项式系数估计可知。

用[三组格构造](gamma_cm_dickmanpairmixedtriple_zh.md)及[单位输出](gamma_cm_dickmanpairmixedgrid_zh.md)中的特解，在 \(a'\) 至 M 上令 \(X_i=(c_i z+h_i)/b_i\)，其中 \(h=(1,0,0)\)。用四个独立增量
\[
 (\Delta z,\Delta Y_i)=2^H(q,c_i(p_i-q)/b_i)/D .
\]
取 \(H=v_2(a'!)+\lfloor\log_2 M\rfloor+4\) 即可保留局部格条件。各增量大小至多
\(\exp(-(n-a')\log a+o(a\log a))\)，对实线性形式
\[
 \mathcal E=\sum_i e^{-b_i}(Y_i-\alpha_{b_i}X_i)
\]
的改变量为 \(2^H L_1(q,p)/D\)，比前述上界再小一个 \(1/k!\) 因子。

按四行舍入逼近实目标 \(z=0,\ Y=(\alpha_1,0,0)\)。误差是系数至多 \(1/2\) 的四个增量之和。因此 \(\mathcal E=o(1/a!)\)。坐标误差乘初值基逆矩阵后仍趋零，所以能恢复 \(O(a)\) 高度的整数权重。[实积分拆分](gamma_cm_dickmanpairmixedsplit_zh.md)的剩余项总计至多 \(\exp(-a'\log a+O(a))=o(1/a!)\)。从 a 开始作[二次高度修正](gamma_cm_dickmanpairmixedsmooth_zh.md)就得到完整网格。
## 下界

先考虑齐次差 \(T=0\)，并要求 \(|U|\le e^{O(a)}/a!\)。写
\(Z=(z,z+b_iY_i/c_i:1\le i\le3)\)。
由积分拆分 \(L_1(Z)=U-\sum w_{id} B_d(b_i)\)，故 \(|L_1(Z)|\le e^{O(a)}/a!\)。有限处条件与[三尺度下界](gamma_cm_dickmanpairmixedthreshold_zh.md)相同，只需把 \(\alpha\) 换成 \(1+\alpha\)。

取 \(k=a,\ n=\lceil(M-1)/4\rceil\)，则 \(J+n\ge M-1+a\)。若 Z 非零，取混合逼近引理中的三行与 Z 作非零行列式 I。仍写 \(B=J!n!\)。在奇素数处按前篇减列，有
\[
 \log|I|\ge 2\log B+\log(a!)-O(a).
\]
这里仅需 \((M-1)!a!/B\) 约分后的分子为 \(e^{O(a)}\) 以内，因为 \(J+n\ge M-1+a\)，该分子整除 \(\binom{J+n}J\)。实处将第一组 p 列换为 \(L_1\) 列，行列式只乘非零常数，故
\[
 \log|I|\le 3\log(J!)-\log(a!)+o(a\log a).
\]
右端减下界为 \((n-a)\log a+o(a\log a)\)，矛盾。所以齐次差 Z 为零。相邻单位解作差仍满足上述条件，区间上端只需将 \(\epsilon\) 减半。于是连续存在将迫使所有 \(S_i\) 最终固定，再由[长区间引理](gamma_cm_dickmanpairmixedlong_zh.md)排除。

因此若 \(\gamma\) 有理，精确值在比例大于 4 时仍可实现，比例小于 4 时也受连续存在的障碍。这一阈值本身不区分有理与无理。


