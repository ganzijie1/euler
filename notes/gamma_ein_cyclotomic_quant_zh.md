# 用有限图的最小能量控制误差

沿用[圆分重数](gamma_ein_cyclotomic_energy_zh.md)的记号，进一步假定
\[
 \log m=(1-a)\log s+O(\log\log s),\qquad
 D\ll s^{1-2a}(\log s)^C.
\]
则
\[
 \log |A^{(m)}(1)/m!|\ge
 \left(a-O\left(\frac1{\log\log s}\right)\right)m\log s .
\]

令 \(l=\log s,\ \delta=l^{-1/4},\ b=a-\delta\)。前文的素数求和只需
\(\sum_{p\le y}(\log p)/p=\log y+O(1)\)
及 \(\sum_{p\le y}1/p=\log\log y+O(1)\)。故所有度数满足 \(a-2\delta-O(1/l)\le d_n\le a+O(1/l)\)。排除整除 \(n\) 的素数的误差由 \(\sum_{p\mid n} x_p\le b\) 及 \(p\ge e^{l^{3/4}}\) 控制。

写 \(\mathcal L v(n)=\sum_{j\sim n} c_{nj}(v_n-v_j)/\mu_n\)，令 \(u_n=\min(1,f_n+\delta)\)。则
\[
 (\mathcal L+4\delta)u(n)\ge0 .
\]
若 \(u_n=1\) 显然成立。否则由范数估计，邻点的 \(f\) 的加权和除以 \(\mu_n\) 至多 \(a f_n+O(\log l/l)\)。这里 \(nD/m\ll e^{-\delta l} l^{O(1)}\)，而 \(-f_n\log f_n\) 至多 1。对每个邻点加上 \(\delta\) 后再截断，故
\(\mathcal L u(n)\ge -(2\delta+O(1/l)) f_n-O(\log l/l)\)，得到断言。

在 \(w_1=1\) 的条件下极小化
\[
 E(w)=\sum_{\{n,j\}}c_{nj}(w_n-w_j)^2+4\delta\sum_n\mu_n w_n^2 .
\]
唯一极小点在非根处满足 \((\mathcal L+4\delta)w(n)=0\)，由最小值原理 \(w\le u\)。所以
\[
 \sum_{p} c_{1p}(1-u_p)\le
 \sum_p c_{1p}(1-w_p)=E(w)-4\delta.
\]
两处求和只取与 1 相邻的素数。最后一个等号由逐点乘 \(w_n\mu_n\) 求和得到。

用前文的 \(\chi\) 作试探函数，\(J=\log(b/\delta)\asymp\log l\)。前文二进分组仍给 \(\sum\mu_n\chi_n^2=O(1/(\delta J^2))\) 和 \(\sum\mu_n v_n=O(1+J)\)。逐父点取素数和，分部求和给积分的误差 \(O(J^2/l)\)，再乘 \(\mu_n/J^2\) 求和仅损失 \(O(1/(\delta l))\)。故 \(E(w)\le E(\chi)=O(1/J)\)。由 \(f_p\ge u_p-\delta\)，从根的邻点求和即得结论。
## 圆弧经过 1

将[圆弧模型](gamma_ein_swept_arc_zh.md)中的扰动换成 \(\epsilon(e^{-z/L}-1/4)\)，定义其余各量相同。令 \(A\) 为最低频率的系数多项式，并取 \(h\ll_r s^{0.02}\log s\)。若 \(r=\gamma\)，则
\[
 \operatorname{ord}_1 A\gg \frac{T\log\log s}{\log s}.
\]

事实上在 \(|z/L-\log4|\le1/10\) 内，调和因子仍为 \(\gg t/L\)，频率间距的衰减仍为 \(e^{-cT}\)。将首项中的 \((1-\mathrm iD)^s\) 除去，代价至多 \(\exp(O(s\epsilon))\)，其他各项中的 \(U^i\) 也至多为 \(\exp(O(s\epsilon))\)。故选择扰动定义中的固定 \(C\) 充分大后，有
\[
 |A(U)|\le e^{-cT}\quad (|U-1|\le c'\epsilon).
\]
这里用到在该 \(z\) 圆盘中 \(D/\epsilon\) 一致趋近 \(e^{-z/L}-1/4\)，后者在中心有简单零点，由 Rouché 定理知所需小圆盘均被覆盖。

记 \(m=\operatorname{ord}_1 A\)。由首个非零归一化导数为高斯整数和 Cauchy 估计，
\[
 0\le\log|A^{(m)}(1)/m!|\le -cT+m(0.49\log s+O(1)).
\]
故 \(m\gg T/\log s\)。可假设 \(m\le T\)，否则结论成立。对整数多项式 \(A(Z)\overline{A(\bar Z)}\) 应用本篇估计，次数上界和重数都乘 2，代入 \(a=0.49\)，得到左端可加强为 \(m(0.49\log s-O(\log s/\log\log s))\)，即得所述下界。
