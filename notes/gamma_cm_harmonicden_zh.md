# 消去伸缩对数后的分母下界

取[临界首项](gamma_cm_harmonicfirst_zh.md)的条件，且 \(p\nmid B\)。定义有理数
\[
 Y=T((1-F_p)^2(pF_p-1)P).
\]
则
\[
 v_p(Y)=p-1,\qquad 0<|Y|\le4(p+1)\|P\|,
 \qquad \operatorname{den}(Y)\ge\frac{p^{p-1}}{4(p+1)\|P\|}.
\]
这里分母指最简正分母，尤其与 p 互素。

事实上 \(Y=pL_p((1-F_p)^2P)\)。在临界首项公式中取 \(b=1,p,p^2\)，后两项在除以 \(p^{p-2}\) 后模 p 为零，故 \(Y/p^{p-1}\equiv-B\pmod p\)。

实数端用 \(K(t)=1/t-1/(e^t-1)\)，则
\[
 T(F_bP)=B(\gamma+\log b)+\int_0^\infty P(e^{-t})K(t/b)\,dt/b.
\]
因 \(tK(t)\) 单调递增，有 \(K(t/b)/b\le K(t)\) 对 \(b\ge1\) 成立。算子多项式在 1 有二重零，故常值与对数项均消失，各系数绝对值之和为 \(4(p+1)\)。由此得到实数估计。非零分子含有因子 \(p^{p-1}\)，即得分母下界。

特别地，若假设固定整数 \(T=B\gamma,\ B\ne0\)，用[全范围范数](gamma_cm_harmonicfull_zh.md)中最大阶的代表，则
\[
 0<|Y|\ll_B (\log p)/p,\qquad
 \operatorname{den}(Y)\gg_B p^p/\log p .
\]
所以这个非零量可以很小。直接对 Y 清分母只会得到绝对值至少为 \(p^{p-1}\) 的整数。

## 大素数对分母的贡献

固定非零 B，假定 \(\|P\|\le \exp(O(N))\)，仍取最大阶 \(s=p-2\)。可进一步得到
\[
 \log\operatorname{den}(Y)\gg p^4/\log p .
\]
这里使用 [Guth–Maynard 论文推论 1.3](https://arxiv.org/pdf/2405.20552#page=2) 的短区间素数定理。

对每个 \(0.8\sqrt M<q<0.9\sqrt M\) 的素数，用第 \(q-1\) 阶矩可得
\(\sum_{q\mid j}w_j\equiv B\bmod q\)。对数关系在此给出 \(\sum_{q\mid j}w_j=-w_{q^2}\)，所以 \(w_{q^2}\ne0\)。令 \(S_j=\sum_{i=j}^N w_i\)，则 \(S_{q^2},S_{q^2+1}\) 至少一个非零。每个 q 选取这样的 j，得到 \(\gg p/\log p\) 个不同的位置，均在上半区。

对每个选取的 j，考察
\[
 (j-1)p^3<\ell\le jp^3
\]
内的素数。这里区间起点为 \(\asymp p^5\)，长度为 \(p^3\)，指数 \(3/5>17/30\)，故素数对数和为 \((1+o(1))p^3\)。在 Y 的各个调和数中，只有最大伸缩 \(p^3\) 才能出现分母 \(\ell\)，且 \(2\ell>Np^3\)。含此分母的项合起来为 \(pS_j/\ell\)。故除非 \(\ell\mid S_j\)，它必留在既约分母中。

由最大值附近积分得 \(\max_{[0,1]}|P|\ll N^2\|P\|\)。在 \(0,1/N,\ldots,1\) 上插值，各基多项式的系数绝对值之和合计至多 \(2^N N^N\cdot 2^N/N!\)，所以 \(\log |S_j|\ll N\)。每个区间因整除而损失的对数和至多 \(O(N)=o(p^3)\)。不同 j 的区间不交，累加得到结论。
