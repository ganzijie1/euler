# 网格可行区间的两端

沿用[有理网格](gamma_cm_dickmanpairmesh_zh.md)的记号。令 \(m=\lfloor n/2\rfloor,\ C=c\Gamma(3-c)/2\)。对 \(\alpha>-1\) 定义
\[
 R_\alpha(u)=\frac{\int_0^\infty v^{-\alpha-1}e^{-uv-1/v}\,dv}
 {\sum_{j\ge0}u^j/(j!\Gamma(j+\alpha+1))},
\qquad
 A_-=C\int_0^\infty uR_{c-2}(u)du,\quad
 A_+=C\int_0^\infty R_{c-1}(u)du .
\]
二者均严格正。在网格上固定普通矩 \(-1,\ldots,n\) 后，允许实权重，\(\sum w_j\log a_j\) 的最小值与最大值分别为
\[
 q-\gamma-m^{-c}(A_-+o(1)),\qquad
 q-\gamma+m^{-c}(A_++o(1)).
\]
对 q 的任一固定内部紧区间一致。因此整个有理检验的分辨率是 \(m^{-c}\)。目标为零时有理权重与实权重等价。

## 正半轴上的极值

用 \(\nu=\mu/x\) 匹配到 \(n+1\) 次矩，目标函数为 \(x\log x\)。对任一正测度 \(\sigma\)（这里取 \(\nu,\mu\) 或 Laguerre 权重）写
\[
 E_j(\sigma,t)=\min_{\deg P\le j,\ P(-t)=1}
      \int\frac{P(x)^2}{x+t}\,d\sigma(x),\quad t>0.
\]
极小多项式为 j 次正交多项式在 \(-t\) 归一化所得，因为允许的变化均为 \((x+t)Q\)。它是高斯求积对 \(1/(x+t)\) 的误差，因 \((1-P^2)/(x+t)\) 次数至多 \(2j-1\) 且在各节点上给出函数值。它也是一切匹配至 \(2j-1\) 次的正测度对该函数积分的最大向下偏差。

将 \(\log x=\int_0^\infty((1+t)^{-1}-(x+t)^{-1})dt\) 代入，知在匹配至 \(2j-1\) 次时，\(x\log x\) 的最大向下偏差为 \(\int t E_j(\nu,t)dt\)。在匹配至 \(2j\) 次时，最大向上偏差为 \(\int E_j(\mu,t)dt\)。后者取 \(\mu\) 的高斯求积权重逐项除以节点，再在零点补质量即可。所补为正，由求积对 \(1/x\) 的误差看出，且 \(\int d\mu/x<\infty\)。以上允许在零点取值 \(0\log0=0\)。积分可先对 t 截断，极限由 \(x|\log x|\) 的可积性保证。对另一奇偶性用相邻两阶夹逼即可。

## 比较 Laguerre 权重

设 \(g_\alpha(x)=x^\alpha e^{-x}\)。对 \(\sigma=\nu,\mu\) 分别取 \(\alpha=c-2,c-1\)，有
\(Cg_\alpha\le d\sigma/dx\le C(1+Kx)g_\alpha\)，见[高度估计](gamma_cm_dickmanpaircost_zh.md)。先考察纯权重。由 Laguerre 多项式正交性及 Rodrigues 公式，
\[
 E_j(g_\alpha,t)=
 \frac{\Gamma(j+\alpha+1)}{j! L_j^\alpha(-t)}
 \int_0^\infty e^{-ts}\frac{s^j}{(1+s)^{j+\alpha+1}}ds.
\]
确实可将极小式中的 \(P^2\) 换成 P，再对核作 Laplace 展开。取 \(t=u/m,\ j/m\to1,\ s=mv\)，得到
\[
 m^\alpha E_j(g_\alpha,u/m)\longrightarrow R_\alpha(u).
\]
分母使用有限展开。积分中 \((v+1/m)^{-\alpha-1}(1+1/(mv))^{-j}\) 对 \(v\ge1\) 至多 \(v^{-\alpha-1}\)，对 \(v<1\) 可用任意固定大阶的二项式下界将其控制在 \(O(v^2)\) 内。故小 u 处积分为 \(O(1+u^{-\beta})\)，\(\beta<1\) 可取稍大于 \(\max(0,-\alpha)\)。大 u 处，归一化分母用前五项给出 \(\gg 1+u^4\)，足够对上面两个积分使用支配收敛。

对原权重，下界直接比较。上界取 \(m-\lfloor\sqrt m\rfloor\le j\le m\) 的上述极小多项式的等权平均，纯权重部分用凸性。多出的 \(Kx\) 部分因 \(x/(x+t)\le1\)，由正交性至多为
\[
 \frac{O(1)}{m}\sum_j\frac{\Gamma(j+\alpha+1)}{j! L_j^\alpha(-u/m)^2}
 =O(m^{-\alpha-1/2}(1+u^4)^{-2}).
\]
故同一极限乘 C 即为原权重的结果。换元积分给出常数 \(A_\pm\)，所有估计在所述紧区间上一致。

## 从连续节点回到网格

取能匹配到至少 \(n+1\) 次矩的最接近的上述高斯或带零点求积测度 \(\tau\)。它对各非负整数幂的积分都不大于 \(\nu\) 的相应值。对高斯求积，这是因为用各节点的函数值和一阶导数作 Hermite 插值后，余项由非负的偶阶导数乘节点差的平方积给出。对带零点求积，将正次幂除以 x 后对 \(\mu\) 用同一结论。故对任意 \(0<r<1\)，
\[
 \int e^{rx}d\tau\le\int e^{rx}d\nu=O((1-r)^{-1}),
\]
由 \(d\nu/dx\ll (1+x^{c-2})e^{-x}\) 得。取 \(r=1-n^{-2}\)，则 \([0,n^2]\) 上每个单位区间 J 都满足
\(\tau(J)\ll n^2\inf_J(d\nu/dx)\)，因 \(d\nu/dx\gg e^{-x}\)。

对网格上非负的 \(F=P+ux\log x\)，仍按 \(\int |F|d\nu=1\) 归一化。前篇的多项式采样误差上界乘上 \(O(n^2)\) 后为 \(O(n^{-2})\)，故 \(\tau\) 下的负部积分为 \(o(1)\)。尾部用前篇的插值上界及 \(\int e^{x/2}d\tau=O(1)\) 即可。

所以 \(\int Fd\tau\ge-o(1)\)，而 \(\int Fd\nu\ge1-o(1)\)。取趋零但大于上述误差两倍的 \(\delta\)，则 \((1-\delta)\tau+\delta\nu\) 对所有网格非负的 F 积分非负。锥分离给出网格表示，故两个极值在网格上都保留其主项。

[数值复算](verify_gamma_dickmanpairgauss.py) 对 \(q=0.57722,0.75,0.95\) 和 \(m=12,24,48,96\) 由有理矩的高精度数值建立 Jacobi 矩阵，同时用修正 Bessel 函数表示极限积分。m 为 96 时两端的偏差绝对值与主项之比分别约为 \((1.107,1.100),(1.104,1.096),(1.048,1.036)\)。这是连续高斯求积的数值检验，尚有有限阶效应。

