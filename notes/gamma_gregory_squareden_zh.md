# 连续整数根平方多项式的积分分母

接续[中段归一化](gamma_gregory_normalization_zh.md)。设 \(N=4n+2,\ M=N/2,\ a=n+1\)，令
\[
 G(x)=\prod_{i=0}^{M-1}(x-a-i)^2,\qquad J=\int_0^1G(x)\,dx.
\]
则 \(\log\operatorname{den} J=(\log2+o(1))N\)。

## 固定范围的大素数

任意固定整数 \(l\ge0\)，考虑 \(M=lp+r,\ 0\le r<p\) 的大素数 p。在模 p 下，
\[
 G=(x^p-x)^{2l}R,\quad R=\prod_{i=0}^{r-1}(x-a-i)^2 .
\]
可设 \(p^2>N+1\)。展开后
\[
 pJ\equiv \sum_{b=0}^{2l}(-1)^b\binom{2l}b
 \sum_{u\ge1}\frac{[x^{up-1-2l+b}]R}{u+b}\pmod p.
\]
当 \(2r<p-1-2l\)，上式为零。当 \(p<2r<2p-2l-2\)，只须取 \(u=1\)。略去与端点距离 \(O_l(1)\) 的例外。利用有限域幂和，此时
\[
 pJ\equiv-\sum_{t\in\mathbb F_p}R(t)H_l(t),\qquad
 H_l(t)=\int_0^1(t-y)^{2l}dy.
\]
因被求和多项式次数严格小于 \(2(p-1)\)，只有 \(p-1\) 次项有贡献。

## 为什么这个和通常非零

R 的非根可写成 \(t=a+r+j,\ 0\le j\le d=p-r-1\)。由整段 p 个根的乘积求导，
\(R(t)=\binom dj^2/(d!)^2\bmod p\)。又 \(2d<p\)，可用非零的 \(\binom{2d}d\) 归一化。对下降阶乘有
\[
 \frac{\sum_j\binom dj^2 j^{\underline k}}{\binom{2d}d}
 =\frac{(d^{\underline k})^2}{(2d)^{\underline k}},\qquad 0\le k\le2l,
\]
由 Vandermonde 卷积可得，仍略去 d 太小的边界。将 \(H_l(a+r+j)\) 按 j 的下降阶乘展开，所得归一化和为固定有理函数，模 p 时可代入
\(a=(M+1)/2,\ r=M,\ d=-M-1\)。
这是 M 的非零有理函数。确实，第 k 个归一化阶乘矩的首项为 \((-M/2)^k\)，平移量 \(a+r\) 的首项为 \(3M/2\)，合并后首项为 \(M^{2l}\)。故使分子或分母为零模 p 的素数总对数权至多为 \(O_l(\log N)\)。

## 汇总

所以对固定 l，除总权 \(O_l(\log N)\) 的例外外，分母含 p 恰当
\(N/(2l+2)<p<N/(2l+1)\)。由素数定理，前 K 个区间贡献
\[
 N\sum_{l=0}^{K-1}\left(\frac1{2l+1}-\frac1{2l+2}\right)+o_K(N).
\]
小素数的剩余权重至多 \(O(N/K)+O(\sqrt N\log N)\)，因为分母整除 \(\operatorname{lcm}(1,\ldots,N+1)\)。先取 N 再取 K 的极限即得结论。

## 只要求原函数的公共分母

令 \(D=N!\operatorname{lcm}(1,\ldots,N+1)\)。对于 \(B=b(J-G)\)，条件 \(DB\in\mathbb Z[x]\) 精确等价于 \(Db\in(\operatorname{den}J)\mathbb Z\)，先比较最高次项，再比较常数项即可。故允许的中段平移量组成等差数列，步长为
\[
 \frac{\operatorname{num}J}{D}
 =\exp\big((\kappa-1+\log2+o(1))N\big)
 =\exp\big((-0.045228\ldots+o(1))N\big).
\]
这允许向任意固定目标做精度较低的指数逼近。中段余项的原有精度更高，所以还需要控制目标和该等差数列之间的距离。

[精确计算](verify_gamma_gregory_squareden.py)在 \(N=50,102,202,402,802,1602,3202\) 上检验了 905 组素数和阶数的消失条件或剩余公式。最后一个样本的 \(\log\operatorname{den}J/N\) 为 0.696038，步长对数除以 N 为 −0.039671。

这里的 D 是零均值修正项所用的分母。原 \(A_N\) 的均值通常非零，若改用[修订后的公共分母](gamma_gregory_normalization_zh.md) \(D'=\operatorname{lcm}(D,J_N)\)，允许的步长改成 \(\operatorname{num}J/D'\)。因 \(\log(D'/D)=o(N)\)，指数主项相同。
