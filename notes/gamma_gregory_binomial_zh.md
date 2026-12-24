# 消去对数的两项 Gregory 权重的统一下界

取整数 \(b>1\)，\(C(Y)=2Y^{b-1}-Y^{b^2-1}\)。其质量为 1 且消去对数。对[原始 Gregory 截断](gamma_gregory_threequarters_zh.md)的全部下标下界
\[
 \liminf\log\operatorname{den}(S_{n+1})/(n\log n)\ge3/4
\]
在 \(b=2\) 时仍成立。下面的证明更普遍地适用于 \(M_k\) 为某个不随 k 改变的非零有理数乘以 \(d^k(b^{k-h}-1)\) 的情形，d 为正整数，h 为固定整数。

## 素数筛选

记 \(k=\lfloor n/p\rfloor\)。对任意固定 \(\epsilon>0\)，在 \(n^\epsilon\le P,\ 2P\le n^{1-\epsilon}\) 上，\(P<p\le2P\) 中满足 \(b^{k-h}\equiv1\bmod p\) 的素数比例一致为 \(o(1)\)。

取一个固定的有限素数集 \(\mathcal L\)，其中的奇素数 \(\ell\) 都充分大。每个满足条件的 p 属于下面三类之一。

1. 所有 \(\ell\in\mathcal L\) 都不整除 \(p-1\)。
2. 存在 \(\ell\mid p-1\) 属于集合，且 b 模 p 是 \(\ell\) 次幂。
3. 存在 \(\ell\mid p-1\) 属于集合，且 \(k\equiv h\bmod\ell\)。

这是因为若 \(\ell\nmid k-h\)，可将 1 写成 \(\ell\) 与 \(k-h\) 的整数线性组合。

第一类比例由固定模算术级数素数定理趋于
\(\prod_{\ell\in\mathcal L}(1-1/(\ell-1))\)。
第二类对每个固定 \(\ell\) 的比例趋于 \(1/(\ell(\ell-1))\)，因为这恰是 p 在 \(\mathbb Q(\zeta_\ell,b^{1/\ell})\) 中完全分裂的条件，略去有限个分歧素数。这里用[完全分裂素数密度公式](https://people.csail.mit.edu/kuat/courses/decimal-expansions.pdf#page=12)。次数由在 b 的一个固定素因子处取赋值得出，该素因子在分圆域中不分歧，且 b 的赋值对充分大 \(\ell\) 不被 \(\ell\) 整除，故添根后的分歧指数为 \(\ell\)。

第三类对固定 \(\ell\) 的比例也趋于 \(1/(\ell(\ell-1))\)。在 \(p\equiv1\bmod\ell\) 中，\(\{n/(\ell p)\}\) 均匀分布，因而落入指定长度 \(1/\ell\) 的区间的比例为 \(1/\ell\)。沿用[素数相位估计](gamma_gregory_primephase_zh.md)，相位只有一次倒数，用固定模的乘法特征展开同余限制。在卷积分解中乘法特征分到两个变量上，短长型中长变量再按模 \(\ell\) 分组，双线性型先作 Cauchy 后长变量的权重消失。其余导数估计只涉及固定模常数。

先选 \(\mathcal L\) 的下端充分大使 \(\sum 2/(\ell(\ell-1))\) 任意小，再让上端足够大使第一类比例也任意小，最后令 n 趋于无穷。结论成立。

## 应用

对 \(b=2\) 的两项权重有 \(M_k=2^{k+1}(1-2^{k-1})\)。由于 \(M_t\equiv M_k\bmod p\)，上述筛选在[四分之三证明](gamma_gregory_threequarters_zh.md)的两段中都只损失 \(o(n\log n)\)，大素数段末尾 \(p>n^{1-\epsilon}\) 可以直接略去，最后令 \(\epsilon\) 趋零。

## 任意固定两项

现在令 \(b>1\) 为任意正有理数，c 是任意非零有理数。则同样有
\[
 \#\{P<p\le2P:b^{\lfloor n/p\rfloor}\equiv c\bmod p\}=o(P/\log P)
\]
在上述 P 区间一致成立。只排除固定的分子分母所涉及的素数。

仍取固定的大奇素数 \(\ell\) 且 \(p\equiv1\bmod\ell\)。令 \(i=k\bmod\ell\)。若条件成立，则 \(b^i/c\) 为模 p 的 \(\ell\) 次幂，故 p 在
\[
 K_i=\mathbb Q(\zeta_\ell,(b^i/c)^{1/\ell})
\]
中完全分裂。除最多一个 \(0\le i<\ell\) 外，扩张次数是 \(\ell(\ell-1)\)，因为选取使 b 赋值非零的固定素数，\(i v(b)-v(c)\) 至多在一个剩余类被 \(\ell\) 整除。例外时域次数也至少为 \(\ell-1\)。

在每个固定的 \(K_i\) 中，[完全分裂素数上的倒数相位](gamma_gregory_splitphase_zh.md)给出附加条件 \(k\equiv i\bmod\ell\) 的条件比例为 \(1/\ell+o(1)\)。把各 i 加起来，所求素数且 \(p\equiv1\bmod\ell\) 的上密度至多 \(2/(\ell(\ell-1))\)。与前面的有限素数集论证合并，得到结论。

特别对任意两个不同正下标、两个固定非零整数系数，矩模 p 消失正好给出这种形式的条件。故 \(3/4\) 下界适用于任意固定两项，包括开头的全部 b。
