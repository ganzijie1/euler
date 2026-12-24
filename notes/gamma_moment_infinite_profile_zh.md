# 无穷缩放误差的变号位置与局部极限

沿用[带符号矩](gamma_moment_infinite_sign_zh.md)。令
\[
 W_r=2^{r+1}\sqrt r,\quad K_r=4^{r(r-1)/2}\frac{\Gamma(2r)}{\Gamma(1+r)},\quad
 w_n=\tfrac12\log(4n),\quad y=\sqrt r\log(w_n/W_r).
\]
当 \(r\to\infty\) 且 \(y\) 在任意固定紧区间中时，一致有
\[
 \frac{(-1)^r(\gamma-Z_n)w_n^{2r}}{K_r\sqrt r}
 =C\int_0^\infty e^{-v^2/8}\sin(vy)\,dv+o(1),\qquad C>0 .
\]
右侧积分与 \(y\) 同号，因对 \(y>0\) 可按正负半波配对。因此在 \(w_n=W_r\exp(\pm u/\sqrt r)\) 附近，固定 \(u>0\)，两边的误差异号。

## Mellin 变换

对 \(0<\Re s<1\) 先乘衰减因子 \(e^{-\epsilon w}\) 再去掉，余弦积分公式给出
\[
 M_\Phi(s)=\Gamma(s)\cos(\pi s/2)
 \left(\Gamma(-s/2)+2\Gamma(2-s)-2\Gamma(-s)\right).
\]
在 \(t=0\) 的两个奇异项合起来积分，可先在 \(\Re s<0\) 计算 \(g\) 的幂矩再延拓。由反射公式
\[
 M_\Phi(s)=-\pi\frac{\Gamma(s)}{\Gamma(1+s/2)}\cot(\pi s/2)
 -\pi\frac{s(s-1)-1}{s\sin(\pi s/2)} .
\]
在 \(s=2r+iu,\ z=2^{iu}\) 上，
\[
 R(2^s)=(-1)^r4^{r(r-1)/2} z^r\Theta_r(z),\qquad
 \Theta_r(z)=R(z)\prod_{k=0}^{r-1}(1-4^{-k}/z).
\]
单位圆上一致趋于 \(\Theta\) 的是 \(\Theta_r\)。它们均含因子 \(1-1/z\)，抵消三角函数在 \(u=0\) 的极点。令 \(C\) 为 \(\Theta\) 在单位圆上的平均值。它是正数，因为其余因子合起来是正实数，\(1-1/z\) 的实部非负且几乎处处为正。

## 在变号点附近反演

考虑 \(M_G=R(2^s)M_\Phi\)。反演时第二项的绝对贡献除以 \(K_r w^{-2r}\) 后是 \(O(r\,\Gamma(1+r)/\Gamma(2r))\)，对正实 \(w\) 一致。第一项用倍角公式，置
\[
 D_r(u)=
 \frac{\Gamma(2r+iu)/\Gamma(1+r+iu/2)}
      {\Gamma(2r)/\Gamma(1+r)}(2\sqrt r)^{-iu}
 =\frac{\Gamma(r+1/2+iu/2)}{\Gamma(r+1/2)}
   r^{-iu/2}\frac r{r+iu/2}.
\]
固定 \(v\)，Stirling 公式给出 \(D_r(\sqrt r v)\to e^{-v^2/8}\)。Gamma 模的 Euler 乘积给出
\[
 |D_r(u)|\le C_1\exp(-c\min(u^2/r,|u|)).
\]
对 \(|u|\le r\) 取乘积前 \(r\) 项即可，较大时取前 \(\lfloor |u|\rfloor\) 项。

令 \(w=W_r e^{y/\sqrt r}\)。由 \(u=\sqrt r v\) 换元，\((-1)^rG(w)w^{2r}/(K_r\sqrt r)\) 等于
\[
 \frac i2\int_{\mathbb R} D_r(\sqrt r v)
 \coth(\pi\sqrt r v/2)\Theta_r(2^{i\sqrt r v})e^{-ivy}dv+o(1).
\]
乘积一致有界，故可将双曲余切换为符号函数，再将周期项按快速振荡取平均 \(C\)。最后一步由三角多项式一致逼近和 Riemann–Lebesgue 引理得到，对有界 \(y\) 一致。合并正负半轴得所述正弦积分。

## 取系数时的误差

在[系数积分](gamma_moment_block_error_zh.md)中取 \(v=n(1-x)\)。在 \(1\le|v|\le r^3\) 的积分线上，
\[
 \operatorname{atanh}\sqrt x=w_n+O(\log r).
\]
反演式允许这样的复扰动，因 \(|\arg w|\ll 1/W_r\)，上面的指数界仍给出可积控制。归一化中的 \(w^{2r}\) 比值趋于 1，扰动后的 \(y\) 变化为 \(o(1)\)，故可一致用同一极限替代。其余 Cauchy 线上的衰减为 \(O(e^{-c r^3})\) 乘 \(O(n^{-1/2})\)，远小于所需尺度，因为 \(\log(K_r\sqrt r/w_n^{2r})=-r^2\log2+O(r\log r)\)。最后除以 \(c_n\) 得证。
