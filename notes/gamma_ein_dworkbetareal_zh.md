# 实鞍点下的单侧 Gamma 逼近

取[Beta 平均](gamma_ein_dworkbeta_zh.md)的 \(b=2^h\)。对固定整数 \(d\ge3\)，令 \(c=2^{-d}\)，
\[
 W_h=\frac h d G_{b,b}(cb)-\frac{h-d}d G_{b,b}(b).
\]
两项中的对数恰好相消。设
\[
 z_c=(1+c+\sqrt{1-6c+c^2})/2,\quad
 f_c(z)=z-1+\log(z-c)-2\log z .
\]
则
\[
 W_h-\gamma\sim
 \frac{h(z_c-c)}{dbc\sqrt{f_c''(z_c)}}e^{b f_c(z_c)}>0.
\]
同时其最简分母 \(D_h\) 满足
\(\liminf \log D_h/(b\log b)\ge 1/6\)，故 \(D_h(W_h-\gamma)\to+\infty\)。

## 解析估计

沿用[共轭鞍点](gamma_ein_dworkbetaphase_zh.md)的竖线公式，将 \(1/2\) 换为 c，取竖线实部为 \(z_c\)。由 \(0<c\le1/8\)，该点为 \(f_c'\) 的较大实根，\(f_c''(z_c)>0\)。令 \(z=z_c+iy\)，有
\[
 |e^{f_c(z)}|=e^{z_c-1}\frac{\sqrt{(z_c-c)^2+y^2}}{z_c^2+y^2}.
\]
它在 \(y=0\) 处取得唯一最大值，因为 \(2(z_c-c)^2>z_c^2\)。与前文相同的高斯积分给出单个主项，振幅为 \((z_c-c)/c\)。

对 c 求导时由鞍点条件得 \(d f_c(z_c)/dc=-1/(z_c-c)\)。在 \(0\le c\le1/8\)，有 \(z_c>3/4,\ z_c-c>5/8\)，故 \(-1/5<f_c(z_c)<0\) 对正 c 成立。因而 \(x=b\) 的误差为低阶项，得到主项和正号。

## 算术估计

沿用[素数带](gamma_ein_dworkbetaden_zh.md)。在唯一可能达到最高分母赋值的一项 \(k=qp\) 处，组合系数的消去条件变成 \(p\mid h-(h-d)2^{dq}\)。对于固定 d 和充分大的 h，这些整数均非零，且对数大小为 \(O_d(q+\log h)\)。同样的加总得到分母结论。
