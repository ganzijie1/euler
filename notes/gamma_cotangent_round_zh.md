# 最小分母插值的系数和误差同时控制

令 \(I=\{1\le N\le M:p\nmid N\}\)，\(|I|\ge k+2\)，\(D=D_p(M,k)\) 为[最小公分母](gamma_cotangent_denominator_zh.md)。可取整数系数 \(a_N\) 满足
\[
 \sum a_N f(1/N)=D f(0)\quad(\deg f\le k),\qquad
 |a_N|\le N^k\exp(O_p(k))
\]
（假设 \(M\ge1+pk\)，于是 \(D\le p^k k!\)）。从而对于 \(P=p^h\)，
\[
 \left|\sum a_NY_{PN}-D\gamma\right|\le P^{-k-1}\exp(O_p(k))k^{k+1}\log(2M).
\]
尤其取 \(M=2p(k+1)^2,\ k\asymp_p P\) 且比例充分小，则 \(D=p^{E_p(k)}\)，线性形式的实误差为 \(O_p(e^{-c_pP})\)。

## 核向量与取整

对 \(I\) 中任意连续 \(k+2\) 个允许节点，写首尾为 \(A,A+m\)。区间内去掉的 \(p\) 倍数为 \(s_1,\ldots,s_t\)，其中 \(m=k+1+t=O_p(k)\)。取
\[
 v_N=(-1)^{N-A}\binom m{N-A}N^k\,
 \frac{\prod_{i=1}^t(N-s_i)}{t!/p^{v_p(t!)}} .
\]
区间外补零。分子连乘是步长 \(p\) 的等差数列，故被 \(t!\) 的全部非 \(p\) 部分整除。对 \(0\le j\le k\)，\(\sum v_N N^{-j}\) 为次数至多 \(m-1\) 的多项式的 \(m\) 阶差分乘常数，故为零。又
\[
 |v_N|/N^k\le 2^m m^t p^{v_p(t!)}/t!=\exp(O_p(k)).
\]
最后一步用 \(m^t/t!\le e^m\)。这些向量的首个非零位置各异，由维数即知张成实核。每个位置至多参与 \(k+2\) 列。

以 \(1+pj,\ 0\le j\le k\) 上的[插值权重](gamma_cotangent_mass_zh.md)乘 \(D\) 为实解，它按 \(N^k\) 归一化的高度至多 \(2^k\)。取任意整数解，将其与实解之差在上述实核基下的系数取最近整数，扣除对应整数向量即得所需上界。

对实误差，将[一致余差](gamma_cotangent_fast_zh.md)展开到 \(k\) 次，截断误差 \(O((C(k+1)/(PN))^{k+1})\)，对奇数阶可使用紧邻的偶数阶估计。乘权求和得到结论。
