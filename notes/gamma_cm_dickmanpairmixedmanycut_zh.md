# 固定 r 个二次幂尺度的区间阈值

取 \(r\ge3,\ b_i=2^i,\ 0\le i<r,\ s=r-2\)。用[三尺度阈值](gamma_cm_dickmanpairmixedfour_zh.md)的记号，要求
\[
 \sum S_i=1,\qquad \sum i S_i=0,\qquad |\gamma+U|\le1/a!,
 \qquad a\le d\le M .
\]
整数权重高度允许 \(e^{O(a)}\)。连续存在的临界比例为
\[
 \rho_r=\frac{r+1}{r-2}=1+\frac3{r-2}.
\]
当 \(M/a\ge \rho_r+\epsilon\) 时，每个充分大的 a 均可用 \(O(a^2)\) 高度的权重实现整个[阶乘网格](gamma_cm_dickmanpairmixedgrid_zh.md)，此处取 \(M=O(a)\)。若 \(M/a\le\rho_r-\epsilon\)，则不可能每个充分大的 a 都有解。未判定边界。

## 无常数列的插值

令 \(V=\{q:\sum q_i=\sum i q_i=0\}\)，任意 s 个坐标在 V 上独立。设 \(J,n\asymp a,\ J-n\gg a,\ sJ-rn\gg a\)。存在 \(s+r\) 个线性无关的整数向量 \((q_i,p_i)\)，\(q\in V\)，满足
\[
 \begin{split}
 \|(q,p)\|&\le J!e^{o(a\log a)},\\
 \left|\sum_i e^{-b_i}(p_i-q_i F_i(1))/b_i\right|
 &\le (J!/k!)e^{o(a\log a)},\\
 p_i-q_i\widehat F_i(1)&\in J!n!\mathbb Z_\ell\quad(\ell\ne2),
 \end{split}
\]
其中 \(k=sJ-rn-\lceil a/\sqrt{\log a}\rceil\)。

取 V 值多项式 q 和 \(p_i=[q_i\widehat F_i]_{\ge0}\)，令负次系数至 n 消失，实端令
\[
 L_x=\sum_i e^{-b_i x}(p_i-q_i F_i(x))/b_i
\]
在 0 消失 k 阶。两条 V 约束使对数和欧拉常数项同时消掉，故 Taylor 系数有理。未知数有 \(s(J+1)\) 个，按[两端插值](gamma_cm_dickmanpairmixedtwo_zh.md)取小解。逐行提升不需 t 列，因为 \(\sum q_i=0\)。按[变权重的秩证明](gamma_cm_dickmanpairmixedvar_zh.md)，若 q 的常数域秩为 \(s'<s\)，只有 \(r'\) 个活跃组，则
\[
 k\le s'J-r'n+O_r(1)\le sJ-rn-(s-s')(J-n)+O_r(1),
\]
矛盾。满秩后取值方法同前。

## 参数

取 \(a_0\) 为实际格构造起点，\(L=M-1+a_0\)，令
\[
 n=\lfloor(sL-a_0)/(s+r)\rfloor,\qquad J=L-n .
\]
则 \(k=a_0+o(a)\)，且
\[
 n-a_0=\frac{sM-(r+1)a_0}{s+r}+O_r(1).
\]
有 \(J-n\gg_r a\)。证明下界时，先把 M 补大到 \(\lfloor(\rho_r-\epsilon/2)a\rfloor\)，额外权重取零，因而可假定 \(M-a\gg a\)。下界时用 \(a_0=a\)，上界时用 \(a_0=\lceil(1+\delta)a\rceil\) 且 \(\delta>0\) 充分小，故 \(n\asymp a\)。

## 上界

照[三组构造](gamma_cm_dickmanpairmixedfour_zh.md)取特解 \(S=(1,0,\ldots,0)\)，在 \(S_i=b_i X_i\) 和 \(Y_i\) 坐标上用增量
\[
 (\Delta S_i,\Delta Y_i)=2^H(q_i,(p_i-q_i)/b_i)/D,\quad
 D=\gcd((M-1)!,J!n!/a_0!)_{\rm odd},
\]
其中 \(H=v_2(a_0!)+\lfloor\log_2 M\rfloor+r+1\)。增量的大小至多 \(\exp(-(n-a_0)\log a+o(a\log a))\)，其对积分误差的贡献还多出 \(1/k!\) 因子。按三组情形逼近相同的实目标，得 \(O(a)\) 高度整数权重及 \(o(1/a!)\) 的总误差。用[核向量](gamma_cm_dickmanpairmixedsmooth_zh.md)修正 U 即得完整网格。平滑函数的支撑需取在 \((1,\rho_r)\) 内的固定紧区间。

## 下界

设齐次输出 \(S\in V,\ |U|\le e^{O(a)}/a!\)。取
\(Z=(S_i,b_iY_i+S_i)\)，如三组情形有 \(|L_1(Z)|\le e^{O(a)}/a!\)。若 Z 非零，与上述整数行中 \(s+r-1\) 行取非零行列式 I，S 仅保留 s 个独立列。令 \(B=J!n!\)。奇素数减列后，当 Z 出现在 p 列时可提出 \(B^{r-1} a!\)，出现在 q 列时可提出 \(B^r/(M-1)!\)，均允许损失总计 \(e^{O(a)}\) 的因子。实处将一列换为 \(L_1\) 后得
\[
 (r-1)\log B+\log(a!)-O(a)\le\log|I|
 \le(s+r-1)\log(J!)-\log(a!)+o(a\log a).
\]
两界之差为 \((n-a)\log a+o(a\log a)\)，矛盾。再用[连续下标作差](gamma_cm_dickmanpairmixedthreshold_zh.md)即可。

任意固定小的相对宽度都能通过增加固定尺度数达到。这个结论同样适用于所有靠近 \(\gamma\) 的网格点，尚未单独排除有理数。
