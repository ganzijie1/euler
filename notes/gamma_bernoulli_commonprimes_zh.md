# 短窗口中不可消掉的公共分母

设整数权重支撑在 \([M,N]\)，质量 \(s=\sum w_n\ne0\)，\(R=\sum w_nf_n\)。若 \(M/N\to1,\ \log|s|=o(N)\)，则无条件有
\[
 \log\operatorname{den}(R)=N+o(N).
\]
不限制权重高度、符号、节点个数和乘积。

取固定整数 \(k\ge1\)，考察
\[
 N/(k+1)<p<M/k
\]
的素数。充分大时 \(p^2>N\)，且任一节点前恰有 \(k\) 个 \(p\) 的正倍数，节点本身不是倍数。于是 \(pR\equiv sH_k\bmod p\)。对每个固定 \(k\)，大素数不整除 \(H_k\) 的分子或分母。除了整除 \(s\) 的素数之外，这些素数都留在最简分母。将 \(k=1,\ldots,K\) 的互不相交区间相加，用素数定理得
\[
 \log\operatorname{den}(R)\ge
 \sum_{k=1}^K\left(M/k-N/(k+1)\right)-\log|s|+o_K(N).
\]
先令 \(N\to\infty\)，再令 \(K\to\infty\)，下极限至少为一。上界用 \(2\operatorname{lcm}(1,\ldots,N)\) 即得。

若 \(M/N\to\lambda>1/2\)，保留各正项得到下界常数
\[
 \liminf\frac{\log\operatorname{den}(R)+\log|s|}{N}
 \ \ge\ \sum_{k\ge1}(\lambda/k-1/(k+1))_+ .
\]
特别是当 \(R\) 为整数且质量次指数时，不能把整个支撑的下端固定在 \(N/2\) 以上。[固定比例最优端点](gamma_bernoulli_optimalband_zh.md)中预留的较小节点区间因此有必要。
