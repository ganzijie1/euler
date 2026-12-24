# 高阶矩条件对 Gregory 绝对余项的限制

令 \(c_1,\ldots,c_M\) 是整数，\(L=\sum c_j\ne0\)，满足前 \(d-1\) 个正次矩消失和每个素数处的赋值消去。取 \(N\ge M\)，考虑[Gregory 积分](gamma_cm_gregorysmall_zh.md)中的
\[
 P(t)=t^N C(1-1/t),\qquad C(X)=\sum_{j=1}^M c_j X^{j-1}.
\]
记绝对余项为
\[
 I=\int_0^1 \frac{|P(t)|\sum_{j\ge0}t^j/(N+j)}
 {t^2(\log^2((1-t)/t)+\pi^2)}\,dt .
\]
当 P 不变号时 \(I=|L\gamma+S|\)。下述估计不需要 S 为整数。

令 \(a=N+1-M,\ k=M-d+1,\ h=2a+M\)。则
\[
 I\gg \frac{1}{N^3\log^2(2N)}
 \frac{|L|\sqrt{2a+2k+1}}{h+k+1}
 \frac{\binom Mk}{\binom{h+k}k}.
\]

## 矩和正交投影

因 \(X C(X)-L\) 在 1 点消失至少 d 阶，
\[
 (t-1)P(t)=t^a(Lt^M+R(t)),\qquad \deg R\le M-d.
\]
这里 \(d\le M\)，否则在 \(1,\ldots,M\) 全部为零、在零点非零的 M 次多项式与矩条件矛盾。以 \(t^{2a}dt\) 为权，取
\[
 J_k(t)=\frac{t^{-2a}}{k!}\frac{d^k}{dt^k}
       (t^{2a+k}(t-1)^k).
\]
分部积分 k 次，J 与次数小于 k 的多项式正交，首项系数为 \(\binom{2a+2k}k\)，且
\[
 \int_0^1 t^{2a+M} J_k(t)\,dt
 =\binom Mk\frac{h!\,k!}{(h+k+1)!}.
\]
令此式中的 M 换为 k 得 \(\|J_k\|_{t^{2a}}^2=1/(2a+2k+1)\)。投影即得 \(\|P\|_\infty\ge\|(t-1)P\|_2\) 的所需下界。由 Markov 导数不等式，P 的绝对值在某个长度 \(\gg N^{-2}\)、与两端距离均 \(\gg N^{-2}\) 的区间上至少为最大绝对值的一半。和式取首项 \(1/N\) 即得 I 的估计。

## 截断长度的必要条件

由[周期差分](gamma_ein_scale_powers_zh.md)，对每个 \(\sqrt M<p\le d\) 有 \(p^{\lfloor(d-1)/(p-1)\rfloor}\mid L\)。故当 \(M/d\to C>1\) 时 \(\log|L|\ge\tfrac12 d\log d-O_C(d)\)。再用
\[
 \binom{h+k}k/\binom Mk\le (2e(N+1)/M)^k
\]
可知若 I 有界，必有
\[
 \liminf\frac{\log N}{\log d}\ge 1+\frac1{2(C-1)}.
\]
特别地，\(M=2d\) 时 \(N\gg d^{3/2}\)。若 \(M/d\to1\)，N 须比任意固定次幂增长得快。以上限制适用于不变号路线，也适用于靠绝对值积分控制误差的路线。允许核内抵消时还需要其他论证。
