# 非零总权重下绝对值积分的显式下界

令 \(A=\sum c_n\ne0,\ 1\le n\le N\)，允许实权重。置
\[
 S=\log(2N\sum |c_n|/|A|),\qquad K(t)=\sum_n\frac{c_n}{n^2+t^2}.
\]
当 \(S=o(N)\) 时，有绝对常数 \(C\) 使
\[
 \int_0^\infty |K(t)|\frac{2t\,dt}{e^{2\pi t}-1}
 \ge |A|\exp(-C\sqrt{NS}).
\]

## 圆盘上的估计

令 \(\eta=\sqrt{S/N}\)，置
\[
 t=N(1-z^2)/(2z),\qquad
 F(z)=t^2 K(t)/A
 =\sum_n\frac{c_n}A\frac{(1-z^2)^2}{(1-z^2)^2+4(n/N)^2z^2}.
\]
各分母的四个根都在单位圆上，\(F(0)=1\)。故在 \(|z|\le1-\eta/4\) 上有 \(\log |F|\le C_1 S\)。令 \(I=[1-2\eta,1-\eta]\)。我们证明
\[
 \int_I\log |F(x)|\,dx\ge-C_2 S.
\]
取 \(R\in[1-\eta/2,1-\eta/3]\) 使边界无零点。在半径 \(R\) 圆盘中分解为有限 Blaschke 乘积与无零函数。后者对数模在原点非负，在边界至多 \(C_1 S\)，由 Harnack 不等式在 \(I\) 上至少为 \(-O(S/\eta)\)。Jensen 公式给出所有零点 \(a\) 满足 \(\sum_a(R-|a|)\le O(S)\)。

对每个零点，记 \(d=R-|a|\)。在正实轴上以 \(|a|\) 代替 \(a\) 只能减小对应 Blaschke 因子的模，故其负对数积分至多
\[
 \int_I\log(1+2d/|x-|a||)\,dx=O(d).
\]
当 \(d<\eta/4\) 时距离至少为 \(\eta/4\)，其余情形令 \(x=|a|+du\)，用对数奇点可积。合并即得所需估计。

在 \(I\) 上 \(t\asymp N\eta,\ |dt/dx|\asymp N\)。对 \(|F|\) 取算术几何平均下界，积分至少为
\(|A|\exp(-O(N\eta+S/\eta))\)，得证。

## 对网格构造的影响

在[非零总权重网格](gamma_elliptic_fullgrid_zh.md)上取 \(Y\) 逼近 \(F\gamma\)，此处 \(F\) 指该文总权重。权重满足 \(S=O(mW)\)，而 \(N=100Bm\)。故绝对值积分除以总权重至少为 \(e^{-o(N)}\)。若实际归一化误差至多 \(e^{-N+o(N)}\)，正负部分必以相对误差 \(e^{-N+o(N)}\) 或更高精度抵消。
