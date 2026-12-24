# 放大 digamma 函数后的整系数一致逼近下界

令 \(F(x)=\psi(1+x)+\gamma\)，\(\rho=3+\sqrt8\)。对所有整数 \(q\ge1\) 和次数不超过 \(n\) 的 \(P\in\mathbb Z[X]\)，一致有
\[
 \|qF-P\|_{[0,1]}
 \ge \exp\left(-(2\log\rho+o(1))\frac{n\log\log n}{\log n}\right).
\]
因此即使可以自由选择放大倍数，也无法达到任意固定底数的指数衰减。这项限制针对整系数一致逼近，不能直接用于只要求积分为有理数的实系数多项式。

## 从 ζ 值构造严格正的小量

在原点展开有 \([x^j]F=(-1)^{j-1}\zeta(j+1)\) 对 \(j\ge1\) 成立。取
\[
 r=\left\lfloor n/(\log n)^2\right\rfloor,\qquad
 k=\lceil\log(4q)/\log(r+1)\rceil,\qquad
 B(Y)=Y^{k+1}\prod_{i=1}^r(1-iY)=\sum b_jY^j .
\]
系数为整数，绝对值和为 \((r+1)!\)。于是
\[
 V=q\sum_j b_j\zeta(j+1)
  =q\sum_{m>r}m^{-k-2}\prod_{i=1}^r(1-i/m).
\]
所有剩余项严格为正。上界为 \(\zeta(2)/4<1/2\)。由第一项及 \(q(r+1)^{-k}\ge1/(4(r+1))\) 有
\[
 V\ge \frac{r!}{4(r+1)^{r+3}}\ge e^{-O(r)}.
\]
因此 \(qF\) 与任意整系数多项式在原点的前 \(k+1+r\) 阶系数中，至少有一处相差 \(\ge V/(r+1)!\)。确实，用带交错符号的 \(b_j\) 作线性组合，整系数多项式给出整数，\(qF\) 给出 \(V\)。

## 从系数回到一致范数

记 \(\epsilon=\|qF-P\|_{[0,1]}\)，可假设 \(\epsilon\le1\)。在 \(t=2x-1\) 坐标下，\(F\) 的第 \(h\ge1\) 个 Chebyshev 系数为
\[
 (-1)^{h+1}\sum_{m\ge1}\frac{4}{\sqrt{(2m+1)^2-1}}
 \left(2m+1+\sqrt{(2m+1)^2-1}\right)^{-h}.
\]
由 \(F=\sum_{m\ge1}(1/m-1/(m+x))\) 逐项展开得到。绝对值上下均为常数倍的 \(\rho^{-h}\)，下界只取第一项即可。因此由第 \(n+1\) 项可知 \(q\rho^{-n}\ll\epsilon\)。特别地
\[
 k+1+r\le(\log\rho+o(1))n/\log n.
\]

在复圆 \(|x|=(\log n)^{-2}\) 上，\(t=-1+O((\log n)^{-2})\)，由 \(T_h(t)\) 的显式公式有 \(|T_h(t)|\le\exp(O(h/\log n))\)。误差函数 \(qF-P\) 的前 \(n+1\) 个 Chebyshev 系数绝对值至多 \(2\epsilon\)，其后各项至多 \(O(\epsilon\rho^{n-h})\)。故在此圆上误差范数至多为 \(\epsilon\exp(O(n/\log n))\)。由 Cauchy 估计
\[
 |[x^j](qF-P)|\le\epsilon\exp(O(n/\log n)+2j\log\log n).
\]
与上一节合并，利用 \(\log((r+1)!)=O(n/\log n)\) 即得结论。

## 对求积判据的意义

整系数多项式 \(P\) 的积分乘上 \(D=\operatorname{lcm}(1,\ldots,n+1)\) 后为整数。若想仅靠一致界推出 \(D|q\gamma-\int P|<1\)，所需的 \(1/D\) 精度违反上述下界。此论证允许积分中发生正负抵消，也未排除使用有理函数或直接估计积分误差的途径。

## 绝对积分与有限个矩

令 \(E=qF-P,\ \epsilon=\|E\|_\infty\)。上面的 Chebyshev 系数估计与 \(\|(T_h(2x-1))'\|_\infty\le2h^2\) 联用，给出 \(\|E'\|_\infty\ll n^3\epsilon\)，无需假定 \(\epsilon\le1\)。因此有一段长 \(l\gg n^{-3}\) 的区间 \(I\) 满足 \(|E|\ge\epsilon/2\)。特别地 \(\int|E|\gg\epsilon n^{-3}\)，同号时 \(|\int E|\) 也满足此界。

若 \(E\) 在开区间内恰有 \(h\) 次变号，变号点为 \(u_i\)，令 \(W=\prod_{i=1}^h(x-u_i)\)。则 \(EW\) 同号，且在 \(I\) 的中间一半有 \(|W|\ge(l/4)^h\)。用 \(W\) 的系数绝对值和至多 \(2^h\) 得
\[
 \max_{0\le j\le h}\left|\int_0^1 x^jE(x)\,dx\right|
 \ge\epsilon(l/8)^{h+1}.
\]
从而若 \(h=o(n/\log n)\)，则这些矩至少有一个绝对值大于 \(e^{-\delta n}\)，对任意固定 \(\delta>0\) 最终成立。这里只在同号时直接控制零阶矩。即使只有一次变号，零阶矩也可能正负抵消，不能把多个矩的最大值换成零阶矩。
