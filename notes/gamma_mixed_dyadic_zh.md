# 二次幂节点的最短消去公式及其既约分母

设 \(m=2^k,\ k\ge1\)，要求在 \(m,2m,\ldots,2^{d+1}m=M\) 上取有理权 \(p_j\)，质量为 1，消去对数与前 \(d\) 个伯努利修正项。记
\[
 Q(X)=\prod_{s=1}^d\frac{4^sX-1}{4^s-1},\qquad
 \tau=k+Q'(1),\qquad P(X)=Q(X)(1+\tau-\tau X).
\]
则 \(P=\sum p_jX^j\) 是唯一解。因为条件为 \(P(1)=1,\ P'(1)=-k,\ P(4^{-s})=0\)，除去 \(Q\) 后的两个条件恰好确定一次商。

令 \(R=\sum p_jg_{2^jm}\)，\(g_n=H_n-1/(2n)\)，以下推导待复核。沿任意 \(k+d\to\infty\)，
\[
 \log\operatorname{den}(R)\sim M,\qquad
 0<\gamma-R,\qquad -\log(\gamma-R)=O((\log M)^2).
\]

## 正误差

写 \(Q(X)=\sum q_jX^j\)。由 Binet 公式
\[
 \log n+\gamma-g_n=\int_0^\infty\frac{dt}{(n^2+t)(e^{2\pi\sqrt t}-1)}.
\]
通分时前 \(d\) 个倒数矩消失，故
\[
 K_m(t)=\sum_j\frac{q_j}{4^j m^2+t}
 =\frac{(-1)^d Q(4^{-d-1})t^d}{m^{2d+2}\prod_{j=0}^d(1+t/(4^jm^2))}.
\]
有 \((-1)^dQ(4^{-d-1})=4^{-d(d+1)/2}\)，且
\(K_{2m}/K_m=(m^2+t)/(4^{d+1}m^2+t)\)。所以积分核为 \(K_m+\tau(K_m-K_{2m})\ge K_m\)。限制在 \(1\le t\le2\) 便有
\(\gamma-R\gg4^{-d(d+1)/2}m^{-2d-2}\)。另一方面 \(\sum|q_j|\) 一致有界，直接得误差至多 \(O(1+\tau)\)。

## 大素数

固定 \(0<\delta<1\)，取 \(\delta M<p\le M\) 的素数，令 \(v=\lfloor M/p\rfloor\)。设 \(H_0=0\)。把 \(P\) 的系数乘 \(\prod_{s\le d}(4^s-1)^2\) 得到整数，清分母后各项高度的对数为 \(O((\log M)^2)\)。除去整除这个公分母的素数后，
\[
 pR\equiv A_v=\sum_{j=0}^d q_j
 \left[H_{\lfloor t_j/2\rfloor}-\tau(H_{t_j}-H_{\lfloor t_j/2\rfloor})\right]\pmod p,\qquad
 t_j=\lfloor v/2^{d-j}\rfloor .
\]
因为 \(p>\sqrt M\) 最终成立，调和数只需计算 \(p\) 的倍数。对正 \(t\)，
\(1/2\le H_t-H_{\lfloor t/2\rfloor}\le1\)。而
\[
 \sum_{j<d}|q_j|/q_d=\prod_{s=1}^d(1+4^{-s})-1<e^{1/3}-1<1/2 .
\]
故 \(\tau\) 的系数绝对值至少为 \(q_d(1/2-(e^{1/3}-1))\)。其余部分为 \(O_\delta(q_d)\)，所以 \(A_v\ne0\) 对充分大 \(M\) 成立。仅有至多 \(1/\delta\) 个不同 \(v\)，所有例外素数的对数和至多 \(O_\delta((\log M)^2)\)。由素数定理，既约分母对数至少为 \((1-\delta)M-o_\delta(M)\)。上界用 \(2\operatorname{lcm}(1,\ldots,M)\) 乘上述公分母即可。
