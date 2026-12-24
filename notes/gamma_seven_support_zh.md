# 不依赖 γ 值的非零项个数下界

设整数 \(c_n\) 支撑在 \([\lfloor R/32\rfloor,36R+6]\)，\(\sum c_n\ne0\)，\(\sum c_n H_{n-1}\) 为整数，且 \(\sum |c_n|\le R^B\)，其中 \(B\) 固定。若对每个 \(\eta>0\) 几乎所有整数 \(m\) 的区间 \([m-m^{\theta+\eta},m]\) 都含素数，则
\[
 \#\{n:c_n\ne0\}\gg_{B,\epsilon}R^{1-\theta-\epsilon}.
\]
可用 [Runbo Li 的第三篇预印本所述结果](https://www.cambridge.org/engage/coe/article-details/6ab6dc334770e67d9232ce45)取 \(\theta=1/24\)。这一步以该预印本的短区间结论为前提。

令 \(L=R/100,\ M=36R+6,\ K=\lfloor M/L\rfloor\)，并置
\[
 f(x)=\sum_{n>x}c_n,\qquad G(x)=\sum_{j\le K} f(jx)/j.
\]
每个素数 \(L\le q\le M\) 均满足 \(q\mid K!G(q)\)，因为 \(q^2>M\)，乘 \(q\) 后仅保留分母为 \(jq\) 的调和项。\(K\) 有界且 \(K!G\) 的绝对值至多 \(O(R^B)\)，故每个非零常值区间中只有 \(O_B(1)\) 个素数。

设非零系数有 \(s\) 个。\(G\) 至多有 \(Ks\) 个跳点。在 \([L,M]\) 内除去长度 \(o(R)\) 的例外集，每个长度 \(R^{\theta+\epsilon}\) 的向左区间都含超过前述常数的素数。这由对有限多个互不相交的小区间应用假设得到，取 \(\eta<\epsilon\)，对实数端点取整。故非零常值区间内除去例外集的点均距左端至多 \(R^{\theta+\epsilon}\)。从而 \(G\) 非零集长度为 \(O_B((s+1)R^{\theta+\epsilon})+o(R)\)。

有限 Möbius 反演给出 \(f(x)=\sum_{j\le K}\mu(j)G(jx)/j\) 对 \(x\ge L\) 成立。于是 \(f\) 非零集长度也有同阶上界。而 \([L,2L]\) 上 \(f\) 恒等于非零的总和，故得到下界。此论证无需符号条件。它给出的指数仍小于 1，尚不能与[假设有理时的五次方上界](gamma_seven_projection_zh.md)产生矛盾。
