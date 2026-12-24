# 同一族有理级数的两端极限

沿用[奇数参数提升](gamma_quantum_bessel_shell_zh.md)，令 \(D=t\,d/dt\)，定义
\[
 D^2A_N=(Nt+t^2)A_N,\quad A_N(0)=1,\qquad
 DG_N=1-A_N^{-2},\quad G_N(0)=0 .
\]
两级数的每项都是 \(N\) 的有理系数多项式。正奇数 \(N=2h+1\) 时 \(A_N=e^t L_h(-2t)\)，由 Wronskian 和原点展开
\[
 Y_{h+1}/A_N=G_N-\log(2t)-H_h-\gamma .
\]
令
\[
 t_N(z)=\frac{2z+Nz^2}{1+N^2},\quad
 d_N=\frac{2+N^2}{1+N^2},\quad
 U_N=A_N(t_N(z)),\qquad V_N=d_NG_N(t_N(z)).
\]
当 \(N\to+\infty\) 以及在任一固定奇素数处 \(N\to0\) 时，都有
\[
 U_N\longrightarrow I(z^2),\qquad V_N\longrightarrow g(z^2)=2S(z^2)/I(z^2).
\]

## 两种缩放

对实端先置 \(x=Nt\)。方程变为 \(D_x^2 A=(x+x^2/N^2)A\)，在 \(N^{-1}=0\) 退化到 \(I(x)\)，对应的 \(G\) 是 \(g(x)\)。又 \(Nt_N\to z^2,\ d_N\to1\)。有限处直接令 \(N=0\)，得到 \(A_0(t)=I(t^2/4),\ G_0(t)=g(t^2/4)/2\)，而 \(t_0=2z,\ d_0=2\)。因上两组方程按次数递推时只除以固定的次数或次数平方，给出每个系数的两个极限。

这些极限在原点的小盘上一致。两种缩放的方程形式均为 \(D^2 A=(\alpha t+\beta t^2)A\)，若参数范数至多 1，则 \((n!)^2[t^n]A\) 在有限处整，在复端可用 \(2^n n!\) 控制，均由递推归纳。故可在小盘上统一求逆及逐项积分。更明确地，奇素数处在 \(|t|_p\le p^{-2}\) 有 \(|A-1|_p<1\)，对 \(G\) 可再缩小一档半径。固定系数的误差分别为 \(O(1/N)\) 和 \(O_p(|N|_p)\)。

## 常数项

固定 \(p\ge5\)，取 \(N=p^k\)。假设 \(\gamma=r\in\mathbb Q\)，在每个地方取相应的对数，定义
\[
 C_N(z)=G_N(t_N(z))-r-H_{(N-1)/2}-\log(2/N),
\qquad
 B_k=\frac{pC_{p^k}-C_{p^{k-1}}}{p-1}.
\]
在实数端 \(C_N=Y_{h+1}(t_N)/A_N(t_N)+\log(Nt_N)\)，于是
\[
 \lim_{\mathbb R}B_k=g(z^2)-2r,\qquad
 \lim_{\mathbb Q_p}B_k=\tfrac12 g(z^2)-r+\log_p2 .
\]
后一式由[单位调和和估计](gamma_quantum_bessel_shell_zh.md)得出。故 \(d_{p^k}B_k\) 的有限处极限常数为 \(-2r+2\log_p2\)。这里的对数非零，因为 \(2^{p-1}\ne1\) 且在 \(1+p\mathbb Z_p\) 上对数单射。

有限处的 \(C_N\) 由系数公式定义，没有使用从正实衰减条件到有限处的额外比较定理。因此尚不能要求两端常数相同。

## 剩余的对数取决于归一化

给定正有理数 \(\alpha\)，把实端的 \(\log(Nt_N)\) 换成 \(\log((N+\alpha)t_N)\)，同时在两端把 \(C_N\) 改成
\[
 C_N^{[\alpha]}=C_N+\log(1+\alpha/N).
\]
这是同一个有理函数的对数。实端的增量趋零，有限处因 \(\log_p N=0\)，增量趋于 \(\log_p\alpha\)。所以
\[
 \lim_{\mathbb Q_p}d_{p^k}B_k^{[\alpha]}
 =g(z^2)-2r+2\log_p(2\alpha).
\]
特别地，\(\alpha=1/2\) 同时消去所有这些素数的差异。它还满足原点归一化 \((N+1/2)t_N\to z\)（有限处）与 \((N+1/2)t_N\to z^2\)（实端）。同样可取 \(N+1/(2(1+N^m))\) 来减小实端改变。故剩余的对数无法独立给出无理性。

[精确核验](verify_gamma_quantum_bessel_bridge.py)比较了 22 组半段单位倒数和及 592 组级数系数。最初推导将半段和中的系数 2 误写成 1，核验失败后已按倍乘公式修正。
