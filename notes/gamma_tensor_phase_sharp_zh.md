# 二进尺度积分的单侧逼近常数

沿用[整数矩的正测度扰动](gamma_tensor_phase_zh.md)。设 \(n=2^k\)，以全部可积实 Laurent 多项式为范围，分别取
\[
 E_+=\inf_{P\ge\log}\mathbb E[P(R)-\log R],\qquad
 E_-=\inf_{P\le\log}\mathbb E[\log R-P(R)].
\]
不等式要求在整个正半轴成立。本节推导
\[
 \lim_{k\to\infty}-\frac{k}{n}\log E_\pm=\frac{\pi^2}3 .
\]
这是研究草稿，尚需独立复核。正测度扰动已经给出上极限。为证明下极限，使用几何等比节点的 Hermite 插值。

## 有限插值的余项

固定 \(\eta>0\) 和充分大的 \(A>1\)，令
\[
 h=(1+\eta)(3k+2)/n,\quad m=\lfloor A/h\rfloor,\quad N=2m+1,\quad
 W(t)=\prod_{j=-m}^m(t-e^{jh})^2 .
\]
取 \(d=N\) 或 \(N-1\)。令 \(P_d(t)\) 等于 \(t^d\log t\) 在这些节点的二重 Hermite 插值多项式除以 \(t^d\)。于是
\[
 \log t-P_d(t)=(-1)^{d+1}\frac{W(t)}{t^d}
 \int_0^\infty\frac{s^d}{W(-s)(t+s)}\,ds .
\]
事实上用 \(\log t=\int_0^\infty((1+s)^{-1}-(t+s)^{-1})\,ds\)，先在有限区间上插值。多项式部分消去，对剩余的 \(1/(t+s)\) 用余项 \(W(t)/(W(-s)(t+s))\)，取极限即可。两种 \(d\) 给出两个方向。所有幂次为 \(O_A(1/h)=o(n)\)。

写 \(x=\log t,\ y=\log s\)，令
\[
 U_h(x)=\prod_{j=-m}^m\left|2\sinh((x-jh)/2)\right|^2,\qquad
 V_h(y)=\prod_{j=-m}^m(2\cosh((y-jh)/2))^2 .
\]
因 \(\sum j=0\)，余项绝对值为
\[
 U_h(x)\int_{\mathbb R}\frac{e^{(N-d)(x-y)}}{1+e^{x-y}}\,\frac{dy}{V_h(y)}
 \le U_h(x)\int_{\mathbb R}\frac{dy}{V_h(y)}.
\]

## 分母积分

\(\log V_h\) 为偶凸函数，保留 \(j=0\) 项并对其余成对项在零处取最小值得 \(V_h(y)\ge V_h(0)\cosh^2(y/2)\)。故积分至多 \(4/V_h(0)\)，且
\[
 h\log V_h(0)\to A^2+4\int_0^A\log(1+e^{-u})\,du
 =A^2+\pi^2/3+O(e^{-A}).
\]

## 分子期望

令 \(X=\log R\)，则对任意固定 \(B_0\)，一致地有
\[
 h\log\mathbb E e^{vX/h}=v^2/(4(1+\eta))+o(1),\quad |v|\le B_0 .
\]
事实上对 \(a=n,2n\)，写 \(z=v/h\)，Stirling 展开给
\[
 \log\Gamma(a+z)-\log\Gamma(a)=z\log a+z^2/(2a)
 +O((1+|z|)/a+|z|^3/a^2).
\]
将 \(n\) 的 \(k+1\) 项和 \(2n\) 的 \(k\) 项（后者取 \(-z\)）相加，乘 \(h\) 后误差趋零。

对任意紧区间，
\[
 h\log U_h(x)\le \Phi_A(x)+o(1),\quad
 \Phi_A(x)=\int_{-A}^A\big(|x-y|+2\log(1-e^{-|x-y|})\big)\,dy.
\]
这里的一致上界可先将对数项从下方截断到 \(-L\)，利用连续函数的均匀 Riemann 和估计，再令 \(L\to\infty\)。截断产生的积分差受实线上对数奇点附近的积分控制，与 \(x\) 无关。因此对固定 \(T>A\)，有
\[
 \limsup h\log\mathbb E[U_h(X){\bf1}_{|X|\le T}]
 \le\max_{|x|\le T}\{\Phi_A(x)-(1+\eta)x^2\}.
\]
确实在每个以 \(x\) 为中心、半径 \(\varepsilon\) 的小区间上取 \(v=2(1+\eta)x\) 用指数矩，概率的 \(h\) 倍对数至多为 \(-(1+\eta)x^2+O_T(\varepsilon)+o(1)\)。有限覆盖后令半径趋零即可。

在 \(|x|\ge T\) 时有 \(h\log U_h(x)\le (2A+h)|x|\)，结合 \(v=\pm(2A+2)\) 的指数矩，尾部期望的 \(h\) 倍对数上极限至多 \(-T+(2A+2)^2/(4(1+\eta))\)，可令 \(T\to\infty\)。

当 \(|x|\le A/2\)，
\[
 \Phi_A(x)\le A^2+x^2-2\pi^2/3+O(e^{-A/2}),
\]
因 \(4\int_0^\infty\log(1-e^{-u})\,du=-2\pi^2/3\)。当 \(|x|>A/2\)，只用 \(\int_{-A}^A |x-y|\,dy\le A^2+x^2\)，减去 \((1+\eta)x^2\) 即得到 \(A^2-\eta A^2/4\)。选 \(A\) 足够大，合并分母积分得到
\[
 \limsup h\log E_\pm\le -\pi^2+O(e^{-A/2}).
\]
先令 \(A\to\infty\)，再令 \(\eta\downarrow0\)，即得结论。

该常数描述积分逼近的极限。插值节点的对数为有理数，但节点本身通常超越，不能将上述最优误差直接当作有理逼近误差。

## 有理系数与分母

对固定的 \(A,\eta\)，取整数 \(L=\lceil C_A/h\rceil\)，在上界中把每个系数向上舍入至 \(2^{-L}\) 的整数倍，在下界中向下舍入。因为每个单项式在正轴上为正，两个单侧条件得以保持。由指数矩估计，附加积分误差至多
\[
 2^{-L}\sum_{|j|\le N} M_j
 \le \exp\big((-C_A\log2+(2A+1)^2/4+o(1))/h\big).
\]
选 \(C_A\log2>(2A+1)^2/4+\pi^2+1\) 即可保留上界。取 \(A\) 逐步增大且 \(\eta\) 逐步减小的对角序列，可使 \(N,L=o(n)\) 同时成立并达到同一极限常数。由[大素数保留](gamma_tensor_binary_scales_zh.md)，相应有理端点的既约分母对数仍至少为 \((2-o(1))n\)。

[数值复核](verify_gamma_tensor_phase.py)取 \(k=5,6,7,8\)，检验复相位在整数矩处的消失、一阶导数及两个方向的插值余项。分别在 \(t=0.72,1.31\) 比较直接插值与数值积分，相对差均小于 \(10^{-45}\)。该检查使用固定七个节点，未检验极限常数。
