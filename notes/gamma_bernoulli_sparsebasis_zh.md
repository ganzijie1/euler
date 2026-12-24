# 两个正前缀整数列的行列式检验

固定 \(f_n=H_n-1/(2n)\)。存在绝对常数 \(0<c<1,\ C>0\)，使 \(\gamma\) 无理等价于无穷多个整数 \(N\) 具有以下性质。可在 \([cN,N]\) 上找到两列整数权重，各有至多 \(CN/\log N\) 个非零节点，且
\[
 0\le W_m=\sum_{n\le m}w_n\le CN\sqrt{\log N},\qquad
 \prod n^{w_n}=1,\quad s=\sum w_n>0,\quad a=\sum w_nf_n\in\mathbb Z.
\]
要求两列的 \((s,a)\) 满足 \(s_1a_2-s_2a_1=1\)。此检验只含整数、有限和及高度界。对于固定比例的支撑和非零行列式，\(N\sqrt{\log N}\) 的前缀高度量级必需，即使允许有符号的前缀。

## 高度下界

设两列前缀的绝对值均至多 \(B\)。由分部求和及乘积一，
\[
 s\log N=\sum_{n<N}W_n\log(1+1/n)=O_c(B).
\]
写 \(E(n)=\gamma+\log n-f_n\)，由[正核表示](gamma_bernoulli_oddthreepoint_zh.md)，此函数为正且递减，\(E(n)\ll n^{-2}\)。故
\[
 |s\gamma-a|=\left|sE(N)+\sum_{n<N}W_n(E(n)-E(n+1))\right|\ll_c B/N^2.
\]
于是 \(|s_1a_2-s_2a_1|\ll_c B^2/(N^2\log N)\)。取所列上界时误差趋零。若 \(\gamma=u/v\) 有理，两列最终都满足 \(su-va=0\)，行列式为零。

## 同时实现两个方向

假设 \(\gamma\) 无理。取任意充分大的下方收敛分数 \(p/q\)，前一个记为 \(p'/q'\)，记 \(e=q\gamma-p,\ e'=p'-q'\gamma\)。有 \(qe'+q'e=1,\ 0<e<1/q\)。对 \(k=2,3\) 取
\[
 (s_k,a_k)=(kq-q',kp-p'),\qquad
 \delta_k=ke+e'=\frac1q+(k-q'/q)e .
\]
因此 \(q<s_k<3q,\ 1/q<\delta_k<4/q\)，两对的行列式绝对值为一，按需交换次序。这个取法允许部分商无界。

此时 \(X_k^2=s_k\log(s_k/\delta_k)/(12\delta_k)\asymp q^2\log q\)。分别在[最优上端构造](gamma_bernoulli_optimalband_zh.md)中固定 \(\epsilon,\eta\) 为充分小的绝对常数，无需让它们趋零。预留段高度为 \(O(X_k)\)，另外两组区间高度为 \(O(s_k\log X_k)\)，因为所用两个比值固定。用[稀疏线性修正](gamma_bernoulli_sparselinear_zh.md)处理最后的调和余量。所以每列前缀高 \(O(q\log q)\)，支撑数 \(O(q/\sqrt{\log q})\)。取两列最大节点的较大者为 \(N\)，得全部要求。

## 尚缺的一步

前缀高度的下界来自行列式，不保证达到这个高度就有独立的两列。上述存在性证明使用无穷多个下方收敛分数。这一输入仍须用独立的算术构造取代。

## 同窗口实例

在 \([14,100]\) 上有[两列整数权重](gamma_bernoulli_sparsebasis.json)，质量与调和项分别为 \((33,19),(59,34)\)，故行列式 \(33\cdot34-59\cdot19=1\)。支撑大小分别为 74、75，最大部分和为 293、276。[精确复核](verify_gamma_bernoulli_sparsebasis.py)直接使用分数运算检查乘积、调和项、全部前缀和行列式。[原搜索程序](verify_gamma_bernoulli_possearch.py)分别调用 run(100,33,19) 和 run(100,59,34) 得到这些数据。一次命中与无穷多次之间仍有差距。
