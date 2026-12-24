# 下标成等比数列时的全部截断长度

取固定非零整数多项式 C，其非零下标包含在 \(A b^j,\ 0\le j\le m\) 内，其中 \(b>1\) 为有理数，下标指次数加一。令 \(M_k=A^k F(b^k)\) 为其幂矩。则
\[
 \liminf_{n\to\infty}\frac{\log\operatorname{den}(S_{n+1})}{n\log n}\ge3/4.
\]
沿用[两项推导](gamma_gregory_binomial_zh.md)，只需证明 \(F(b^{\lfloor n/p\rfloor})\equiv0\bmod p\) 在 \(P<p\le2P,\ n^\epsilon\le P,\ 2P\le n^{1-\epsilon}\) 中只占 \(o(1)\)。

把 F 分解为有理不可约因子，略过单项式。对某个非零根 \(\alpha\)，令 \(K=\mathbb Q(\alpha)\)。略去有限个素数。若该因子在 \(b^k\) 处模 p 为零，则 K 有剩余次数 1 的 p 上素理想，在此模下 \(\alpha\equiv b^k\)。取充分大的固定奇素数 \(\ell\) 并要求 \(p\equiv1\bmod\ell\)。若 \(i=k\bmod\ell\)，则该素理想在
\[
 K_i=K(\zeta_\ell,(b^i/\alpha)^{1/\ell})
\]
中完全分裂。这里使用模该素理想的两多项式 \(X^\ell-1,X^\ell-b^i/\alpha\) 均分裂且无重根。

除至多一个 i 外，\([K_i:K]\ge \ell(\ell-1)/[K:\mathbb Q]\)。取 K 中使 b 赋值非零的某固定素理想，充分大的 \(\ell\) 时它在添入 \(\zeta_\ell\) 后不分歧。与前文相同，除至多一个剩余类外，\(b^i/\alpha\) 的赋值不被 \(\ell\) 整除，故在添根时产生 \(\ell\) 倍的分歧指数。剩下的 i 也有 \([K_i:K]\ge(\ell-1)/[K:\mathbb Q]\)。

每个符合的 p 在 \(K_i\) 内至少产生 \([K_i:K]\) 个范数为 p 的素理想。由[素理想定理](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/10.0_pp_168_198_The_Prime_Number_Theorem.pdf#page=27)与[理想指数和](gamma_gregory_splitphase_zh.md)，在 \(K_i\) 中范数位于 \((P,2P]\)、且 \(\lfloor n/N\mathfrak p\rfloor\equiv i\bmod\ell\) 的素理想数为 \((1/\ell+o(1))P/\log P\)。指数和的理想部分对任意固定数域都成立，转回有理素数时这里只用到上述下界，故不要求 \(K_i/\mathbb Q\) 正规。

于是合计比例至多 \(2[K:\mathbb Q]/(\ell(\ell-1))+o(1)\)。再对 F 的所有不可约因子合计，按[有限集合筛选](gamma_gregory_binomial_zh.md)取充分多充分大的 \(\ell\)，即得结论。

## 乘积与下标的判别

更一般地，若 \(M_k=A^k\prod_{i=1}^r F_i(b_i^k)\)，其中 A 为正有理数，\(b_i>1\) 为固定有理数，\(F_i\) 为固定非零有理多项式，仍有同一下界。对每个因子分别使用本篇的素数计数，再取有限并即可。例如取任意整数 \(b_i>1\)，幂矩为
\(\prod_i(2b_i^k-b_i^{2k})\)
时，展开即给出整数下标与整数权重。其质量是 1，且幂矩在零点的导数为零，所以对数消失。

单条等比数列的判别也直接。把各下标与最小下标的比写成各素数赋值组成的向量。这些整数向量的有理秩至多一，当且仅当下标都在一条正有理等比数列上。充分性由向量全部为某个本原整数向量的整数倍，选定公比大于 1 后各次幂均非负。
