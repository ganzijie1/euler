# 四项差分给出的正项级数

用[四项分母检验](gamma_bernoulli_oddcontrol_zh.md)中的 \(B_n\)，写 \(x=3(n+1)\)。直接通分得
\[
 b_n=-B_n(f)=
 \frac{8(x^4+2x^2-9)}{x(x^2-1)(x^2-4)(x^2-9)}>0.
\]
令 \(h_n=\#\{j\ge0:3^j\le n\}\)。则
\[
 \gamma=\frac12+\sum_{n\ge1,\ n\ {\rm odd}} h_n b_n.
\]
事实上，记 \(a_n=f_{3n}-f_n\)，有 \(a_n-a_{n+2}=b_n\)，且 \(a_n\to\log3\)。先对 \(n\ge 3^j\) 的奇数求和得到 \(a_{3^j}-\log3\)。再对 \(0\le j<m\) 求和得到 \(f_{3^m}-f_1-m\log3\)，令 \(m\to\infty\) 即得。各项非负，交换求和合法。

## 任意截断位置

设 \(X\ge3\) 为奇数，\(m\) 满足 \(3^{m-1}<X\le3^m=Y\)。截断到 \(n<X\) 后连同常数项的部分和为
\[
 S_X=f_Y-m(f_{3X}-f_X).
\]
由 \(b_n=8/(27n^3)+O(n^{-4})\)，以及奇数求和的步长 2，
\[
 \gamma-S_X\sim \frac{2m}{27X^2}.
\]
也可用 \(h_n=m+O(1+\log(n/X))\) 直接估计尾和。

## 最简分母

对任意趋于无穷的奇数截断点，
\[
 \log\operatorname{den}(S_X)\sim3X.
\]
上界来自 \(\operatorname{lcm}(1,\ldots,3X)\) 和素数定理。下界固定 \(0<\delta<1\)，对 \(\delta X<p\le3X\) 的素数，略去整除 \(3XY\) 的素数。充分大时 \(p^2>3X\)，因此
\[
 pS_X\equiv H_{\lfloor Y/p\rfloor}-
 m(H_{\lfloor3X/p\rfloor}-H_{\lfloor X/p\rfloor})\pmod p.
\]
括号内严格为正，三个下标均不超过 \(3/\delta\)。右端属于有限种关于 \(m\) 的一次式，其斜率都非零。清掉仅依赖 \(\delta\) 的分母后，对充分大的 \(X\)，其绝对值至少为一，至多 \(O_\delta(m)<p\)。这些素数因此全部保留在最简分母中。略去的素数对数权重为 \(O(\log X)\)，其余给出 \((3-\delta+o(1))X\)。再令 \(\delta\downarrow0\)。

特别地，任何截断子列都不能使清分母后的正尾项趋零。
