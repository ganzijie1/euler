# 密集支撑时逐个权重的限制

沿用[同号积分下界](gamma_cm_harmonicsparse_zh.md)。允许任意支撑 \(S\subset[1,N]\)，令 \(s=|S|\)。这里不要求 T 为整数。令 \(E=|T-B\gamma|\)，假定原函数 U 不变号。则对每个 \(a\in S\) 有
\[
 |w_a|\le C a^2s^4 E
 \exp\{O(a)+ 2a\log(1+s^2/a^2)\}
 \prod_{b\in S\setminus\{a\}}\frac{a+b}{|a-b|}.
\]
特别地，若 \(a=\min S,\ Qw_a\) 是非零整数，则
\[
 \log\frac1{QE}\le 6a\log(N/a)+O(a+\log N).
\]
因此当权重公分母为 \(\exp(o(N))\) 且误差按 N 指数衰减时，最小下标必须至少是 N 的固定正比例。

## 实轴估计

写 \(D(t)=\prod_{b\in S}(1+t^2/b^2)\) 与 \(P(t)=R(t^2)D(t)\)。对 \(t\ge0\)，
\[
 (\log D)'(t)\le\int_0^\infty 2t/(t^2+x^2)\,dx=\pi
\]
（零点单独取导数零）。在 \([t,t+1]\) 上 D 变化至多为常数倍。令 H 为该区间上 \(|P|\) 最大值。由多项式导数界，有长度 \(\gg s^{-2}\) 的子区间使 P 同号且 \(|P|\ge H/2\)。如前文配对积分，得
\(\int_t^{t+1}|U|\gg s^{-4}H/D(t)\)。因 \(-f'(v)\gg e^{-2\pi v}\)，得到
\[
 |R(t^2)|\ll s^4 E e^{2\pi t}.
\]
另一方面前文给出 \(\max_{[0,s]}|P|\le E\exp(O(s))\)。在该区间等距插值，得 \(t>s\) 时
\[
 |R(t^2)|\le |P(t)|\le E\exp(O(s))(t/s)^{2s}.
\]

## 复点估计

函数
\[
 F(z)=R(z^2)\prod_{b\in S}\frac{z-ib}{z+ib}
\]
在闭上半平面没有极点，实轴模为 \(|R(t^2)|\)。通过 \(z=ia(1+\zeta)/(1-\zeta)\) 映至单位圆盘，使用对数均值不等式，得
\[
 \log|F(ia)|\le\int_{\mathbb R}\frac{a\log |R(t^2)|}{\pi(a^2+t^2)}\,dt .
\]
扣除 \(\log(Cs^4 E)\) 后，\(|t|\le s\) 部分的上界为 \(2a\log(1+s^2/a^2)\)。外侧用 \(a/(\pi t^2)\) 乘 \(O(s)+2s\log(|t|/s)\) 积分，贡献 \(O(a)\)。代入
\[
 |F(ia)|=\frac{|w_a|}{4a^2}\prod_{b\ne a}\frac{|a-b|}{a+b}
\]
即得。对最小下标，用 \(\prod_{a<b\le N}(a+b)/(b-a)=\binom{N+a}{2a}\) 得第二式。

