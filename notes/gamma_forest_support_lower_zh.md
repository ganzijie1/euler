# 调和数整数条件迫使非零权重分散

给定 \(1\le n\le M\) 上的整数 \(w_n\)，设
\[
 W_j=\sum_{n\le j}w_n\ge0,\quad W_M=S>0,\quad
 \sum_n w_n\log n=0,\quad \sum_n w_n(H_n-1/(2n))\in\mathbb Z .
\]
若对固定 \(C,d>0\) 有 \(S\le M^d\)，且有
\[
 \sum_{n<M}W_n/n^3\le C S\log M/M^2,
\]
则 \(s=\#\{n:w_n\ne0\}\) 满足
\[
 s\gg_{C,d,\varepsilon} M^{41/43-\varepsilon}
\]
对每个 \(\varepsilon>0\) 成立。这里使用 [Runbo Li 预印本定理 1.1](https://arxiv.org/pdf/2407.05651#page=2) 的短区间素数结论。结论适用于[有限判据](gamma_forest_criterion_zh.md)的全部解。

## 调和数的模素数条件

取 \(K=\lceil c\sqrt{\log M}\rceil,\ L=M/K\)，常数 \(c\) 稍后取定。对实数 \(x\ge L\)，置
\[
 f(x)=S-W_{\lfloor x\rfloor},\quad
 G(x)=\sum_{j=1}^K f(jx)/j,
\]
其中 \(W_n=S\) 对 \(n\ge M\) 成立。\(G\) 在 \([L,M]\) 内只有至多 \(sK\) 个可能的跳点 \(n/j\)，其中 \(w_n\ne0\)。

若素数 \(p\in[L,M]\) 且不是上述可能跳点，则 \(w_{jp}=0\) 对全部 \(j\) 成立。因 \(p^2>M\)，将整数调和投影乘以 \(p\) 后模 \(p\) 化简，半项没有贡献，调和数的 \(jp\) 项贡献为 \((S-W_{jp-1})/j=f(jp)/j\)。故 \(G(p)\equiv0\pmod p\)。

由假设 \(W_n\ll S M\log M\)，故 \(K!G(x)\) 为绝对值至多 \(M^{O(1)}\) 的整数，使用了 \(K\log K=o(\log M)\)。于是每个非零常值开区间内最多有固定个数的素数，因为它们都整除同一个非零整数且至少为 \(L\)。

## 由短区间估计控制非零集

记 \(\theta=2/43+\eta\)，其中 \(\eta>0\) 充分小。上述短区间定理表明，除去 \(O_B(M/\log^B M)\) 个整数起点 \(m\in[L,M]\)，每个 \([m,m+m^\theta]\) 都含有趋于无穷多个素数。这里按二倍区间求和，\(B\) 可取充分大。故在 \(G\) 的每个非零开区间内，距右端大于 \(M^\theta+1\) 的整数起点都属于例外集。计长度得
\[
 |\{x\ge L:G(x)\ne0\}|\ll_B (1+sK)M^\theta+M/\log^B M .
\]

有限 Möbius 反演给出 \(f(x)=\sum_{j\le K}\mu(j)G(jx)/j\)，因为 \(f(y)=0\) 对 \(y\ge M\) 成立。于是 \(f\) 的非零集长度至多为上述长度乘 \(1+\log K\)。

## 正部分和强制的长度

在 \([L,2L)\) 上若 \(f(x)=0\) 则 \(W_{\lfloor x\rfloor}=S\)。由带权和上界，该集合长度至多
\[
 \frac{(2L)^3}{S}\sum_{n<M}W_n/n^3
 \le 8CL\log M/K^2 .
\]
取 \(c^2>16C\) 即得 \(f\) 的非零集长度至少 \(L/2\)。合并得
\[
 s\gg M^{1-\theta}/(K^2(1+\log K)).
\]
选 \(\eta<\varepsilon\) 并吸收对数损失即得所述下界。

这一推导只给出证书复杂度的必要条件。与[稀疏取整](gamma_forest_sparse_zh.md)的 \(O(M/\log M)\) 上界仍有差距。
