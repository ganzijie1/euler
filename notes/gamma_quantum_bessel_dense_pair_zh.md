# 有理点两两差值的超越性与基点的自由度

沿用[伸缩函数](gamma_quantum_bessel_dense_scale_zh.md)的记号
\[
 h(x)=\log x-\psi(x)-1/(2x),\qquad E(s)=\sum_j w_jh(js).
\]
权重为有限支撑的有理数。以下论证只需 [Baker 定理](https://mathworld.wolfram.com/BakersTheorem.html)。结论为研究草稿，未核查优先权。

## 一个充分条件

设 \(b=\sum w_j\ne0,\ o=\sum_{j\ {\rm odd}}w_j\)。假定 \(2o/b\notin\mathbb Z\)，并且对某素数 \(p\ge5\)，
\[
 v_p(w_1)=0,\qquad v_p(w_j)\ge1\quad(j>1).
\]
则任意两个不同的正有理点 \(s,t\) 都满足 \(E(s)-E(t)\) 超越。

记 \(C(x)=\cot(\pi x)\) 并在整数点规定其值为零。[有理点的 Fourier 公式](gamma_quantum_bessel_dense_rational_zh.md)中共轭项配对后，\(\psi(x)+\gamma\) 为有理数、正代数数的实对数的代数系数线性组合及 \(-\pi C(x)/2\) 之和。最后一项也可由反射公式对比小数部分 \(u,1-u\) 得到。若差值代数，取实对数的有理线性基并加入 \(i\pi=\log(-1)\)，由 Baker 定理必有
\[
 \sum_j w_j D_j=0,\qquad D_j=C(js)-C(jt).
\]

把赋值延拓到相关分圆域，规范为 \(v_p(p)=1\)。对非平凡单位根 \(\zeta\)，有 \(0\le v_p(1-\zeta)\le1/(p-1)\)，因为只有纯 \(p\) 幂阶才有正赋值，阶为 \(p^k\) 时为 \(1/\varphi(p^k)\)。令 \(z_x=e^{2\pi ix}\)，若其为 1 则改取 \(-1\)，于是
\[
 C(x)=i\frac{z_x+1}{z_x-1},\qquad
 C(x)-C(y)=\frac{2i(z_y-z_x)}{(z_x-1)(z_y-1)}.
\]
故每个非零 \(D_j\) 的赋值介于 \(-2/(p-1)\) 和 \(1/(p-1)\) 之间。若 \(D_1\ne0\)，第一项的赋值严格小于其余各项，矛盾。

若 \(s-t\in\mathbb Z\)，由 digamma 递推，差值为 \(b\log(s/t)\) 加有理数，超越。余下的 \(D_1=0\) 情形只可能是一点为整数，另一点为非整数半整数。令前者为 \(s\)。由 \(\psi(1/2)=-\gamma-2\log2\)，差值为
\[
 b\log(s/t)-2o\log2+\mathbb Q
\]
中的元素。若对数部分为零，取 2 进赋值得 \(v_2(s/t)=2o/b\)，矛盾。非零对数部分由 Baker 定理超越。

例如 \(E(s)=h(s)+10h(2s)-5h(4s)\) 满足条件，取 \(p=5,b=6,o=1\)。此时 \(E(1)=6\gamma-77/24\)。

## 任意指定有理偏移和消失阶数

给定 \(r\in\mathbb Q,\ D\ge1\)，可以同时做到上述两两差值超越和
\[
 b=1,\qquad\sum w_j\log j=0,\qquad
 \sum w_j j^{-l}=0\quad(1\le l\le D),\qquad E(1)=\gamma-r.
\]
令 \(h_j=H_j-1/(2j)\)，写
\[
 U(X)=(X-1)^2\prod_{l=1}^D(1-2^l X)=\sum u_kX^k,\qquad
 L=\sum u_k h_{2^k}.
\]
有 \(L\ne0\)。由 Bertrand 定理取 \(2^{D+1}<q<2^{D+2}\) 的素数，仅最后一个调和数中出现分母 \(q\)，首项系数为带符号的 2 的幂，故 \(v_q(L)=-1\)。

选充分大的素数 \(p>2^{D+2}\)，使 \(r\) 在该处整且 \(L\) 为单位。置
\[
 P(X)=\prod_{l=1}^D\frac{1-p^l X}{1-p^l},\qquad
 W(X)=P(X)(1-P'(1)(X-1))=\sum W_k X^k.
\]
先把 \(W_k\) 放在下标 \(p^k\)。由 \(W(1)=1,W'(1)=0,W(p^{-l})=0\)，前三组等式成立。又 \(v_p(W_k)\ge k\)，故 \(A=\sum W_k h_{p^k}\) 在该处整，且 \(W_0\equiv1\bmod p\)。

再定义 \(V(X)=(X-1)^2\prod_{l=1}^D(1-3^lX)=\sum v_kX^k\)。同样由最大下标一半和最大下标之间的素数得到 \(L'=\sum v_k h_{3^k}\ne0\)。选 \(p\) 时一并要求 \(p>3^{D+2}\) 且 \(L'\) 为单位。由
\[
 p h_{pm}\equiv h_m\pmod p\quad(1\le m<p),\qquad
 L_p=\sum u_k h_{p2^k},\qquad v_p(L_p)=-1,
\]
及同理 \(v_p(L'_p)=-1,\ L'_p=\sum v_k h_{p3^k}\)，可作如下修正。同余由抽出调和和式中所有 \(p\) 的倍数直接得到。

取 \(c=p/(2p+1),\ d=(r-A-cL_p)/L'_p\)。在 \(p2^k\) 加 \(cu_k\)，在 \(p3^k\) 加 \(dv_k\)，重合处累加。两系数均有至少 1 的赋值。因为 \(U(1)=U'(1)=U(2^{-l})=0\)，且 \(V\) 满足相应的 3 进制等式，前三组约束保持。调和和变为 \(r\)，奇下标权重和为 \(o=1+c\)，故 \(2o\) 不是整数。

## 对无理性问题的限制

对每个有理候选 \(r\)，即使额外要求 \(E(s)=O(s^{-2\lfloor D/2\rfloor-2})\) 于正实无穷远（由 digamma 展开自动成立），这些构造仍然可行。若 \(\gamma=r\)，函数在 1 为零，在其他正有理点全部取超越值，完全符合上述结论。要排除此情形，需要能约束基点本身的额外信息。此构造没有控制清分母后的高度。
