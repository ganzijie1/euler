# 单条二倍序列的分母与系数下界

令 \(X=2^k,\ h_j=H_j-1/(2j),\ S=\sum_{i=0}^k a_i h_{X/2^i}\)，其中 \(a_i\) 为整数，\(a_0\ne0\)。若 \(S\in\mathbb Z\)，则
\[
 \log |a_0|\ge (1/2+o(1))X .
\]
事实上 \(X/2<p<X\) 的素数只在首项出现且 \(pS\equiv a_0\bmod p\)。这就排除了在单条二倍序列上通过小权重完成消分母。

更一般地，若 \(\log\max |a_i|=o(X)\)，有
\[
 \log\operatorname{den}S
 = X\sum_{m\ge1,\ F_m\ne0}\frac1{m(m+1)}+o(X),
 \qquad F_m=\sum_{i=0}^k a_i H_{\lfloor m/2^i\rfloor},\quad H_0=0.
\]
对固定 \(m\) 及 \(X/(m+1)<p\le X/m\) 的素数，充分大时 \(pS\equiv F_m\bmod p\)。非零的 \(F_m\) 分子对数为 \(o(X)\)。用素数定理并在固定大整数处截断，尾部素数的对数和至多 \(O(X/m)\)（这里 \(m\) 为截断点），所有高次幂的额外贡献为 \(o(X)\)。再使截断点增大即得等式。
因为 \(F_{2u+1}-F_{2u}=a_0/(2u+1)\)，每对至少一项非零，故
\[
 \liminf X^{-1}\log\operatorname{den}S\ge
 \sum_{u\ge0}\frac1{(2u+1)(2u+2)}=\log 2.
\]

对 \(S=k h_{X/2}-(k-1)h_X\)，每个固定 \(m\) 上
\(F_m=H_m-k(H_m-H_{\lfloor m/2\rfloor})\) 最终非零，故分母对数为 \(X+o(X)\)。此时对数和为零，质量为一，且 \(\gamma-S=(3k+1)/(12X^2)+O(k/X^4)\)。
