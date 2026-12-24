# 沿单位圆小弧提取最低频率

固定有理数 \(r\)。令 \(L=\lceil s^{1.51}\rceil,\ T=L/s,\ z=w^2\)，定义
\[
 D(w)=2f(w)-f(w^2)-r+\epsilon e^{-z/L},
 \qquad \epsilon=1/\lceil C s/T\rceil
\]
其中 \(C\) 为固定充分大常数。取高斯整数 \(a_{ijk}\)，\(0\le i,j,k\le s\)，不全为零。记 \(\mathrm i=\sqrt{-1}\)，设
\[
 S(w)=\sum_{i,j,k}a_{ijk}
 (1+\mathrm iD)^i(1-\mathrm iD)^{s-i}e^{-(j+\sqrt2 k)z}.
\]
在 \(\operatorname{ord}_0 S\ge L\) 的约束下，最小对数高度 \(h=\log\max |a_{ijk}|\) 满足
\[
 s^{0.02}\ll_r h\ll_r s^{0.02}\log s .
\]
这里下界对每个固定 \(r\) 都成立。

## 最低频率

可以假设 \(h\le s^{0.025}\)。对每个 \((j,k)\) 记 \(A_{jk}(U)=\sum_i a_{ijk}U^i\)，取非零系数多项式中频率最小者 \(A\)，对应 \(\lambda=j+\sqrt2k\)。令 \(d=\gamma-r,\ B=(1+d^2)^{1/2}\)，在右半平面用主根定义
\[
 F(z)=B^{-s} e^{\lambda z} S(\sqrt z).
\]
\(B\) 只用于实数估计。取 \(t=cT\)，其中 \(c>0\) 充分小。从 \(|w|=\sqrt{2t}\) 缩至 \(\sqrt t\)，原点消失给因子 \(2^{-L/2}\)，指数增长损失为 \(O_r(st)+h+O(\log s)\)。故 \(\log|F|\le-c_1L\) 在内半圆弧成立。

在 \(\Re z\ge0,\ |z|\ge t\) 上，
\[
 |D(\sqrt z)-d|\le \epsilon+O(1/t)
\]
由 \(E_1(\sqrt z)\) 的指数衰减及 \(E_1(z)\) 的水平射线积分得到。故
\(\log|F|\le h+O(\log s)+s\epsilon+O(s/t)\)，因为 \(|1\pm \mathrm i d|=B\)。用[半平面调和估计](gamma_ein_real_rates_zh.md)的因子 \(t\Re(1/z)\)，在 \(L\le z\le 2L\) 得 \(\log|F|\le -c_2T\)。这里先定 \(c\) 再取 \(C\) 充分大，且 \(s/t=o(T)\)。

在该实区间内除去 \(((1-\mathrm iD)/B)^s\) 的代价至多为 \(\exp(O(s\epsilon+s/t))\)。其余频率间距至少 \(1/((1+\sqrt2)s)\)，而 \(U=(1+\mathrm iD)/(1-\mathrm iD)\) 的模为 1。增大 \(C\) 即得
\[
 \log |A(U)|\le -c_3 T.
\]
由于两端的 \(D\) 值之差是 \((e^{-1}-e^{-2})\epsilon+o(\epsilon)\)，且辐角为 \(2\arctan D\)，像覆盖长度 \(\gg_r\epsilon\) 的圆弧。非零高斯整数多项式在单位圆的平均对数非负，其他部分的上界为 \(h+\log(s+1)\)。因此
\[
 h+\log(s+1)\gg_r T\epsilon\asymp T^2/s .
\]

## 上界及限制

原点前 \(L\) 项的系数可用固定分母的 \(O_r(s)\) 次幂、\(\lceil Cs/T\rceil^s\)、\(L^L\) 及 \((L!)^2\) 的乘积清分母。所得 \(\mathbb Z[\sqrt2,\mathrm i]\) 的四个整数分量高度对数为 \(O_r(L\log s)\)。对普通整数未知量用抽屉原理，得 \(h\ll_r L^2\log s/s^3\)。两侧相差一个对数因子。

中心由 \(d\) 改变只会转动小弧并改变常数，故本估计没有辨认出 \(d=0\)。
