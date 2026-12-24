# 从插值增量到节点误差的指数

沿用[节点唯一性](gamma_bt_noderigidity_zh.md)的记号，以 \(n\) 表示正整数下标。设 \(f_n\) 比任何负幂都小，并且对某个 \(\mu>\log 2\) 有
\[
 |c_k|\le \exp(-\mu k+o(k)).
\]
不要求节点差为有理数。置 \(s=\sqrt{e^\mu-1}\)，则
\[
 \limsup_{n\to\infty}\frac{\log|f_n|}{n}
 \le -2(s-\arctan s).
\]
特别地，[连续节点的插值指数](gamma_cm_dickmanrecipbinetrate_zh.md)代入后给出 \(-2\pi\)。因此只要有理节点差的分母对数除以下标的上极限严格小于 \(2\pi\)，节点差便最终为零。

## 可变截断

先固定 \(\log2<\nu<\mu\)，以下用 \(b=\sqrt{e^\nu-1}\)，\(a=b-\arctan b\)。令 \(M\) 为最接近 \(an\) 的正整数。由全阶消失得到的各阶系数恒等式，对每个有限 \(M\) 给出
\[
 f_n=-\sum_{k\ge n} c_k \sum_{m<M}[z^m]P_k\,n^{-2m}
       +\sum_{k<n}c_k\sum_{m\ge M}[z^m]P_k\,n^{-2m}.
\]
第二项在 \(M<n\) 时必须保留。对于 \(k\ge n\)，因 \(P_k(n^{-2})=0\)，可将负的低次和换成高次和。这里 \(b>1\)，所以每个 \(k<n\) 都在 \(bn\) 左侧。

对 \(k\le bn\) 用高次和，对 \(k>bn\) 用低次和。令 \(r=(b/k)^2\)。按 \(n^{-2}/r\) 与 1 的大小比较，两个和的绝对值分别都至多
\[
 (k/(bn))^{2M} P_k(-r)
 \le (1+b^2)(k/(bn))^{2M} \exp(kJ(b)),
\quad J(b)=\int_0^1\log(1+b^2t^2)\,dt=\nu-2a/b .
\]
常数项 \(k=0\) 没有贡献。结合 \(|c_k|\ll_\nu e^{-\nu k}\)，得到
\[
 |f_n|\ll_\nu \sum_{k\ge1}(k/(bn))^{2M}e^{-2ak/b}.
\]
和式被其连续积分加最大值的两倍控制。积分为
\[
 \frac{(2M)!}{(bn)^{2M}}\left(\frac{b}{2a}\right)^{2M+1}
 =O_b(\sqrt n\,e^{-2an}),
\]
最大值在 \(k=bM/a\) 取得，量级为 \(O_b(e^{-2an})\)。令 \(\nu\uparrow\mu\) 即得 \(\mu>\log2\) 时的结论。
