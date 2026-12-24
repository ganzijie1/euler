# 奇数节点上的整数权重与调和投影

取奇数 \(a>m\)，令 \(n_i=a+2i\)，\(0\le i\le m\)。则
\[
 C_i=(-1)^{m-i}\binom{n_i+m}i\binom{n_i-i-1}{m-i},\qquad
 A_m(a)=\sum_{i=0}^m C_i f_{n_i}
 =\frac{4^m}2H_m+\frac12\sum_{j=0}^{2m+1}\binom{2m+1}j H_{a+j-1}.
\]
有 \(\sum C_i=4^m\) 和
\[
 4^m\gamma+\sum_i C_i\log n_i-A_m(a)
 =4^m\int_0^\infty
 \frac{\prod_{j=1}^m(t+j^2)}{\prod_{i=0}^m(t+n_i^2)}
 w(t)\,dt>0.
\]
从头到尾没有 \(\log 2\)。在 \(a/m\to T\ge1\) 固定时，误差对数除以 \(m\) 趋于
\[
 \log4-(T+2)\log(T+2)+T\log T .
\]
这里用与[平方节点](gamma_bernoulli_bary_zh.md)相同的上、下界，指数由零点核值和 Stirling 公式得到。

## 证明调和公式

把积分中的核写成简单分式，两两平方差分解即得 \(C_i\)。令核为 \(K_m(a)\)，有
\[
 4m K_m(a)=(m-a)K_{m-1}(a)+(3m+a)K_{m-1}(a+2).
\]
因此 \(mA_m(a)=(m-a)A_{m-1}(a)+(3m+a)A_{m-1}(a+2)\)。初始值为 \(f_a\)。

令 \(G_m(a)=2^{-2m-1}\sum_j\binom{2m+1}jH_{a+j-1}\)。对 \(J\sim\operatorname{Bin}(2m-1,1/2)\)，由 Pascal 公式
\[
 (m-a)G_{m-1}(a)+(3m+a)G_{m-1}(a+2)-4mG_m(a)
 =\mathbb E\left[\frac{a}{a+J}+\frac{2m+a}{a+J+1}\right]=2.
\]
最后一步用 \(\mathbb E[J/(a+J)]=\mathbb E[(2m-1-J)/(a+J+1)]\)。故 \(4^m(G_m(a)+H_m/2)\) 满足同一递推，结论成立。
