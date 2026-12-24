# 固定有符号截断的误差不能消到所有阶

沿用[奇分母计算](gamma_orbit_q_odd_zh.md)。固定有限个实数 \(\alpha_i\)，下标可为负整数，且 \(\sum_i\alpha_i=1\)。令
\[
 a=1/16,\quad D=aN,\quad W(z)=\sum_i\alpha_i z^i,\quad
 r=(2+\sqrt3)/4,\qquad \phi(z)=(z-1)^2/2+a\log z .
\]
当 \(N=2^k\) 趋于无穷时，存在非负整数 \(j\) 和非零实数 \(b\)，使
\[
 \tfrac12(\gamma+\log(2N))-\sum_i\alpha_i T(N,D+i)
 \sim b\,e^{N\phi(r)}N^{-j-1}.
\]
即使 \(W(r)=0\) 也包括在内。由此[相邻截断](gamma_orbit_q_odd_zh.md)中任意两组固定有理系数的分母乘误差都趋于无穷，因为后一个尺度误差指数更小，而 \(-\phi(r)<1/8\)。

## 高斯竖线

取标准正态变量 \(X\)，令 \(Z=1+\mathrm i X/\sqrt N\)。由指数母函数，\(\mathbb E Z^h=a_h(N)\)。又
\(\mathbb E[-\log(1-Z)]=\frac12(\gamma+\log(2N))\)，因为辐角期望为零，且由 Gamma 倍乘公式得 \(\mathbb E\log |X|=-(\gamma+\log2)/2\)。因而误差为
\[
 \frac{\sqrt N}{\mathrm i\sqrt{2\pi}}
 \int_{r-\mathrm i\infty}^{r+\mathrm i\infty}
 e^{N(w-1)^2/2}\int_0^w z^D W(z)\frac{dz}{1-z}\,dw .
\]
内层原函数由有限几何和得到。原竖线在实部 1，向左移至实部 \(r\) 时在 1 处绕左侧小半圆，其贡献为 \(O_N(\delta|\log\delta|)\)。远处水平线由高斯衰减控制。

在内层置 \(z=w e^{-u}\)，定义 \(F(z)=zW(z)/(1-z)\)。双积分中的指数为 \(N(\phi(w)-au)\)，振幅为 \(F(we^{-u})\)。因 \(r^2-r+a=0\)，有 \(\phi'(r)=0,\ \phi''(r)=1-a/r^2>0\)。在 \(w=r+\mathrm i y\) 上
\[
 \Re\phi(w)-\phi(r)=-y^2/2+(a/2)\log(1+y^2/r^2)\le-\phi''(r)y^2/2.
\]
振幅在该竖线上至多为 \(C(1+|y|)^C e^{Cu}\)，因此只需考察 \(y,u\) 都接近零的邻域，其余贡献相对指数小。

## 把两个积分合成一个

在 \(r\) 附近取解析坐标 \(\xi\)，使 \(\phi(r)-\phi(w)=\xi^2\)，逆映射 \(w(\xi)\) 满足 \(w'(0)=\mathrm i\sqrt{2/\phi''(r)}\)。可把短竖线变形为 \(w(\xi),-\eta\le\xi\le\eta\)。具体地取竖线端点虚部与新端点相同，以水平段连接。水平长度 \(O(\eta^2)\)，在连接段上 \(\Re\phi\le\phi(r)-\eta^2/2\)，振幅在邻域内无极点。故误差仍相对指数小。

置 \(\tau=\xi^2+au\)。当 \(0<\tau<\eta^2\) 时，\(-\sqrt\tau\le\xi\le\sqrt\tau\)。有
\[
 we^{-u}=\exp\left(\frac{\phi(r)-\tau-(w-1)^2/2}{a}\right)=z(w,\tau).
\]
将 \(\tau\ge\eta^2\) 的指数小部分略去，误差主积分为
\[
 \frac{\sqrt N e^{N\phi(r)}}{\mathrm i a\sqrt{2\pi}}
 \int_0^{\eta^2}e^{-N\tau}B(\tau)\,d\tau,\qquad
 B(\tau)=\int_{w(-\sqrt\tau)}^{w(\sqrt\tau)} F(z(w,\tau))\,dw .
\]
由端点交换，\(B(\tau)=\sqrt\tau\sum_{j\ge0}b_j\tau^j\) 在零点附近收敛。若第一个非零系数为 \(b_j\)，直接按 \(\tau=v/N\) 缩放可得所称渐近式，常数为 \(b_j\Gamma(j+3/2)/(\mathrm i a\sqrt{2\pi})\)。

## 非零性

若全部 \(b_j\) 为零，则把 \(\tau\) 延拓到负实数，两个端点变为 \(\phi(w)=\phi(r)-\tau\) 的两个正实根，分别位于 \((1-r,r)\) 和 \((r,1)\)。取 \(\phi(r)<\tau<0\)，这两根始终存在，因为 \(\phi(1-r)>0,\ \phi(r)<0,\ \phi(1)=0\)，且这两个区间上导数分别为负、正。记 \(s=\tau-\phi(r)>0\)，则
\[
 z(w,\tau)=\exp(-(s+(1-w)^2/2)/a)<1.
\]
两根之间沿实线的积分是 \(s\) 的实解析函数，与零点附近的延拓相同，至多差一个方向。它应在整个区间恒等于零。

然而当 \(s\downarrow0\)，右根为 \(1-s/a+O(s^2)\)，左根收敛到 \((1-r,r)\) 的内点。由 \(W(1)=1\)，在 1 的固定小邻域内
\[
 F(z(w,\tau))=\frac{a}{s+(1-w)^2/2}+O(1).
\]
这一段积分以 \(s^{-1/2}\) 的量级发散，其余部分有界，矛盾。故存在第一个非零系数。
