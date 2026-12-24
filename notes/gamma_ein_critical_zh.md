# 平方根阶差分的临界常数

取 \(k\sim c\sqrt n,\ c>0,\ I(c)>0\)，沿用[差分公式](gamma_ein_growing_value_zh.md)。有
\[
 b_{n,k}(\gamma)\sim (-1)^{k+1}\frac{8 k!(n-k)!}{(n+1)!},
 \qquad
 \log|\gamma-r_{n,k}|=-I(c)\sqrt n+o(\sqrt n)
\]
其中
\[
 \lambda=\frac{c+\sqrt{c^2+1/2}}{2},\quad
 I(c)=2\lambda+c\log\frac{\lambda-c}{c}.
\]

## 差分的主项

在取系数公式中使用 \(R=n/2\)，\(m=n-k\)。在 \(|z|=R,\ |\arg z|=|\theta|\le1/4\) 上，对 \(D_\gamma(\zeta)\) 用中心 \(z\)、半径
\(\rho=R\cos\theta-4\sqrt R\)
的圆估计导数。整个圆盘有 \(\Re\zeta\ge4\sqrt R,\ |\zeta|\le2R\)，足以使含 \(E_1(\zeta)\) 的交叉项小于任意固定负幂。因此一致地
\[
 D_\gamma(\zeta)=-4/\zeta-12/\zeta^2+O(R^{-3/2}).
\]
余项的 \(k\) 阶导数至多为
\[
 O_c(k! R^{-k-3/2}\exp(O(k\theta^2))).
\]
此处用到 \(k=O(\sqrt R)\)。外层积分的权重有 \(e^{n(\cos\theta-1)}\)，故角积分带来 \(O(n^{-1/2})\) 因子。在 \(|\theta|>1/4\) 上可用前文半径 1 的粗界，指数损失足以吸收 \(k\log R\)。比较系数积分中 \(-4/z\) 的精确贡献，归一化前的误差与主项之比为
\[
 O_c\left(\frac{e^n(n+1)!}{\sqrt n\,n^{n+1}} R^{-1/2}\right)=O_c(n^{-1/2}).
\]
第二个 Laurent 项与第一项的贡献比为 \(6(k+1)/(n+2)\)，故得首式。

## 斜率和临界参数

在[斜率公式](gamma_ein_growing_value_zh.md)中写 \(B_{n,k}=S+(-1)^{k-1}J\)，其中 \(S\) 为正和部分。令
\(P_0=8k!m!/(n+1)!\)，则
\[
 J=2\int_0^{1/2}x^{k-1}(1-x)^m\,dx
 \sim 2(k-1)!m!/n!,\qquad J/P_0\sim(n+1)/(4k).
\]
被截去的积分至多为 \(2^{-m}\) 的常数倍，故精确到相对指数误差。

写 \(t=\sqrt n,\ u=j/t,\ a=k/t\)。当 \(u\) 有界且 \(u\ge a\) 时，正和第 \(j\) 项与 \(P_0\) 比值的对数为
\[
 t\big(2u-u\log(8u)-(u-a)\log(u-a)-a\log a\big)+O(\log n).
\]
由 Stirling 公式直接得到，约定 \(0\log0=0\)。相邻项之比为
\[
 \frac{j(n-j)}{2(j+1-k)(2j+1)(2j+2)}.
\]
所以 \(u\) 充分大时尾项一致几何下降。上式括号的导数为 \(-\log(8u(u-a))\)，最大点满足 \(8u(u-a)=1\)。代入得到
\[
 \log(S/P_0)=t I(a)+O(\log n).
\]
因此 \(I(c)>0\) 时正和占优，得到开头的误差式。\(I(c)<0\) 时积分占优，得到 \(\gamma-r_{n,k}\sim4k/(n+1)\)，与奇偶无关。

由 \(I'(c)=\log((\lambda-c)/c)\)，唯一最大点为 \(c=1/4\)，最大值 1。正零点约为 \(1.01762518\)。在该零点附近仍需比较多项式因子。

## 误差的前因子

令 \(\lambda=\lambda(a)\)。在最大点的固定小邻域，Stirling 公式保留平方根项得到
\[
 \frac{S_j}{P_0}=(1+o(1))
 \frac{\exp(-u^2/2)}{8\sqrt2\pi u\sqrt{a(u-a)}}\exp(t g_a(u)),
\]
其中 \(g_a\) 为上文括号中的函数。这里使用
\[
 \frac{S_j}{P_0}=\frac{(n+1)!}{4(n-j)!}
 \frac{\binom jk}{j\,2^j(2j)!},
 \qquad
 \frac{n!}{(n-j)!}=n^j\exp(-u^2/2+o(1)).
\]
在 \(|u-\lambda|\le t^{-2/5}\) 内二阶展开的指数余项为 \(o(1)\)，其余项由严格凹性和前述尾部估计忽略。按高斯积分求和得到
\[
 \frac S{P_0}\sim
 \frac{\sqrt t\, e^{-\lambda^2/2}}{8\sqrt{\pi\lambda a(2\lambda-a)}}e^{t I(a)}.
\]
特别地，在 \(k=\sqrt n/4+O(1)\) 时
\[
 \gamma-r_{n,k}\sim(-1)^{k+1}\sqrt{6\pi}\,e^{1/8}\, n^{-1/4}e^{-\sqrt n}.
\]
若 \(k=c_*\sqrt n+O(1)\)，其中 \(c_*\) 为 \(I\) 的正零点，则 \(S/P_0\asymp\sqrt t\)，而 \(J/P_0\asymp t\)，仍由积分占优。

[两种精度递推](verify_gamma_ein_critical.py)对 \(n=16k^2\) 的八个实例分别使用 240 和 320 位十进制精度。在 \(k=10,20,30\) 时，实际有向误差与首项的比值约为 \(1.022323,1.009159,1.005749\)。这是数值复核，未采用严格区间运算。

## 同时取得同一首项和密度分母界

在 \(2^l\le n<2^{l+1}\) 取 \(g_l=\lfloor 2^{l/8}\rfloor\)。固定奇偶 \(e\in\{0,1\}\)，取最接近 \(\sqrt n/4\) 且模 \(2g_l\) 同余于 \(e\) 的整数 \(k\)，平局取较小者。则 \(k-\sqrt n/4=O(n^{1/8})\)，故
\[
 \sqrt n\,(I(k/\sqrt n)-1)=O(n^{-1/4}).
\]
前述误差首项完全不变，且奇偶可以预先指定。

设 \(N=2^l\)。此时整个二进区间只有 \(O(N^{3/8})\) 种阶数，且固定阶时[分母证明](gamma_ein_growing_shift_zh.md)与[根高度证明](gamma_ein_root_height_zh.md)中每个偏移组的清分母次数至多 \(O(\sqrt N)\)。故丢弃的下标数至多为 \(O(N^{7/8}\log^{O(1)} N)\)。各组内的清分母对数代价至多为 \(O(\sqrt N\log^{O(1)} N)\)。两份证明的密度结论均保持。特别地，在密度 1 的下标上，选这两个相邻奇偶族的任意一个，其逼近误差乘上约分分母均趋于无穷。
