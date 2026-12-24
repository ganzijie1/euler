# Binet 积分正多项式余项的最优指数与首项

令 \(G(m)=\log m+1/(2m)-\psi(1+m)\)，记
\[
 w(t)=\frac1{e^{2\pi\sqrt t}-1},\qquad
 u(t)=w(t)-w(4t)=\frac1{2\sinh(2\pi\sqrt t)} .
\]
由 [Binet 公式](gamma_bernoulli_bracket_zh.md)，
\[
 G(m)=\int_0^\infty\frac{w(t)}{m^2+t}\,dt,\qquad
 J(2m)=G(m)-G(2m)=\int_0^\infty\frac{u(t)}{m^2+t}\,dt .
\]
取 \(n=2d+1\)。令 \(E_v\) 为以下积分在实多项式 \(P\) 上的最小值
\[
 \int_0^\infty\frac{P(t)v(t)}{m^2+t}\,dt,\qquad
 \deg P\le2d,\quad P(-m^2)=1,\quad P|_{[0,\infty)}\ge0.
\]
使用[交换积分](gamma_pollaczek_swap_zh.md)的 \(I_n,r_n\)，则
\[
 E_u=I_n(2m)/r_n(2m),\qquad E_u\le E_w\le 2E_u.
\]
进一步，若 \(n/m\) 在正实数的固定紧区间内，则
\[
 E_w\sim 2\pi\exp\left[-4m\operatorname{arsinh}(n/(2m))
 -2n\operatorname{arsinh}(2m/n)\right].
\]

## 极值

记 \(q_n(t)=r_n(2i\sqrt t)/(2i\sqrt t)\)，是 \(d\) 次实多项式。写 \(z=m^2\)。因 \(r_n(2m)/(2m)=q_n(-z)\)，\(P_n(2m)/(2m)\) 为次数小于 \(d\) 的多项式（这里 \(P_n\) 是递推的分子），并且
\[
 J(2m)-P_n(2m)/r_n(2m)=O_n(z^{-2d-1}),
\]
其中 \(I_n(2m)=O_n(m^{-n})\) 由积分直接估计。乘以 \(q_n(-z)\) 再取无穷远展开中 \(z^{-1},\ldots,z^{-d}\) 的系数，得到 \(q_n\) 对测度 \(u(t)dt\) 正交于全部次数小于 \(d\) 的多项式。相应余项恰为
\[
 \int_0^\infty\frac{q_n(t)^2 u(t)}{q_n(-z)^2(z+t)}dt.
\]
事实上把 \(q_n(-z)\) 写为 \(q_n(t)\) 加上 \(z+t\) 的倍式，比较多项式部分即可得到一次幂的积分表示，再用正交性换成平方。

半轴非负多项式可写成若干 \(A_i^2\) 与 \(t B_i^2\) 的和，次数分别满足 \(\deg A_i\le d,\deg B_i<d\)。这可将 \(P(y^2)\) 分解成复多项式与其共轭的乘积，再对实部虚部取奇偶分解。对每个 \(A_i\) 减去 \(A_i(-z)q_n(t)/q_n(-z)\) 后，其差被 \(t+z\) 整除，正交性使积分交叉项为零。因 \(\sum_i A_i(-z)^2\ge1\)，最小值由归一化的 \(q_n^2\) 达到。\(w/u=1+e^{-2\pi\sqrt t}\) 给出二倍界。

## 比值趋于一

先固定 \(n\) 令 \(m\to\infty\)，在
\[
 \int_0^\infty\frac{q_n(t)^2 u(t)}{m^2+t}\,dt=\frac{I_n(2m)r_n(2m)}{4m^2}
\]
中比较前两项。令 \(M=4m\)。由 \(\operatorname{artanh}z=z+z^3/3+\cdots\)，\(r_n(2m)\) 除以 \(M^n/n!\) 后为
\(1+n(n-1)(n-2)/(3M^2)+O_n(M^{-4})\)。
对积分作伸缩 \(t=y/M\)，\(I_n(2m)\) 除以 \((n-1)!/M^n\) 后为
\(1-n(n+1)(n+2)/(3M^2)+O_n(M^{-4})\)。这里可在 \(y\le M^{1/4}\) 展开，其外由 \(e^{-y}\) 控制。因此 \(q_n^2 u\) 的总质量为 \(1/(4n)\)，归一化后 \(t\) 的均值为 \(n^2/8\)。由 Jensen 不等式上式左边至少为 \(1/(4n(m^2+n^2/8))\)。

对 \(y=2\sqrt t\) 由生成函数求导，
\[
 q_n(t)=\frac2n[z^{n-1}]\frac{((1+z)/(1-z))^{iy}}{1-z^2}.
\]
在 \(|z|=1-1/n\) 上分子绝对值至多 \(e^{\pi y/2}\)，分母倒数绝对值的圆周均值为 \(O(\log n)\)，由到两极点的距离积分可知。故
\[
 \int_0^\infty\frac{q_n(t)^2 u(t)e^{-2\pi\sqrt t}}{m^2+t}\,dt
 \ll\frac{\log^2 n}{m^2n^2}.
\]
在 \(n\asymp m\) 时这说明使用 \(u\) 的最优多项式处理 \(w\) 只增加 \(O(\log^2 n/n)\) 的相对误差。

## 双鞍点

取 \(0<z<1\) 使 \(n=4mz/(1-z^2)\)，置
\[
 \Phi=2m\log\frac{1+z}{1-z}-n\log z,\qquad
 b=n(1+z^2)/(1-z^2).
\]
则 \(r_n(2m)\sim e^\Phi/\sqrt{2\pi b}\)，\(I_n(2m)\sim e^{-\Phi}\sqrt{2\pi/b}\)。第一式在半径 \(z\) 的圆周上用 Cauchy 公式，第二式用积分变量 \(ze^v\)。两主指数的二次部分分别是 \(-b\theta^2/2\) 与 \(-bv^2/2\)。在宽度 \(n^{-2/5}\) 内三次余项为 \(O(n^{-1/5})\)，其外圆周上用模长严格递减，积分上用实相位的严格凹性，尾部相对指数小。因 \(z\) 远离 0 与 1，估计一致。代入 \(\Phi=2m\operatorname{arsinh}(n/(2m))+n\operatorname{arsinh}(2m/n)\) 得结论。

要超过[一次关系的精度阈值](gamma_pollaczek_small_values_zh.md) \(e^{-2m}\) 一个固定指数量，余项的次数比例必须超过方程
\(2\operatorname{arsinh}(c/2)+c\operatorname{arsinh}(2/c)=1\)
的正根 \(c\approx0.2706566011\) 一个固定正量。该阈值尚未计入系数高度。
