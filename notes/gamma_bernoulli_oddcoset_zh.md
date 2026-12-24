# 固定乘积为 3 的整数判据

令 \(w\) 仅用 \([A,N]\) 的奇数节点，所有权重均为整数。要求
\[
 \prod_n n^{w_n}=3,\qquad \sum_n w_n f_n\in\mathbb Z .
\]
记这些列上 \(Q(w)=\sum_{i,j}w_i w_j/(i+j)^2\) 的最小值为 \(D_N\)。则
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 D_N\to0\quad\Longleftrightarrow\quad\liminf D_N=0 .
\]
此处仅需 \(\log3\) 的无理性。

## 有理计算

[精确枚举](verify_gamma_bernoulli_oddcoset.py)计算放宽权重为实数、保留整数 \(s,a\) 的最小值。将二元部分按 Gauss 约化，基向量的平方长度为 \(p\le q\)，内积 \(b\) 满足 \(2|b|\le p\)。若实中心坐标为 \((\alpha,\beta)\)，超出实极小值的代价为
\[
 p(i-\alpha+(j-\beta)b/p)^2+h(j-\beta)^2,\qquad h=q-b^2/p\ge3p/4 .
\]
先舍入 \(j\) 再舍入 \(i\) 给出上界 \((p+h)/4<h\)，所以最优 \(j\) 只需查 \(\beta\) 的上下取整，再对修正后的第一坐标取整。

在 \(N=27,39,51,63,75,87,99,111\) 时最优 \((s,a)=(5,4)\)，在 \(123,147\) 时变为 \((31,19)\)。放宽后的值从 \(99\) 到 \(111\) 由约 \(0.051907\) 回升至 \(0.054735\)，到 \(147\) 为 \(0.030966\)。这只排除了该放宽量在全部取样阶数上的单调性。

## 从实列到整数列

指定质量 \(s\) 和调和项 \(a\) 为整数。存在有该质量和乘积的整数列。取窗口中的首次三次幂 \(3^j\)，即用 \(s[3^j]+(1-js)([3A]-[A])\)。调和项可按[完整网格](gamma_bernoulli_oddfullgrid_zh.md)补齐。[整数化误差](gamma_bernoulli_oddjetgram_zh.md)只对实列和整数列的差使用零赋值条件，故对固定乘积 3 仍成立。于是
\[
 0\le D_N-\min_{s,a\in\mathbb Z} U_N(s,a,1)\ll N^{-8}.
\]

## 两个方向

由[三元型估计](gamma_bernoulli_oddternary_zh.md)，
\[
 D_N\asymp\min_{s\in\mathbb Z}
 \left(\|s\gamma+\log3\|_{\mathbb R/\mathbb Z}^2+
 \frac{1+s^2(\log N)^2}{N^4}\right).
\]
对 \(s=0\) 直接用 \((\log3)^2>0\)，对其余整数用 \(|s|\ge1\)。若 \(\gamma=u/v\) 有理，第一项至少为 \(\|v\log3\|_{\mathbb R/\mathbb Z}^2/v^2>0\)。若 \(\gamma\) 无理，任意小精度都可先取固定 \(s\) 用无理旋转的稠密性实现，再令 \(N\) 趋向无穷。

进一步，对无理 \(\gamma\) 的任意充分大收敛分数 \(p/q\)，存在 \(0\le s<q\) 使 \(\|sp/q+\log3\|\le1/(2q)\)。从而 \(\|s\gamma+\log3\|\le3/(2q)\)。取 \(N\equiv3\bmod6,\ N\sim q\sqrt{\log q}\)，得到 \(D_N\ll\log N/N^2\)。尚缺无条件的趋零子列。
