# 改变有理网格时的典型分母

固定 \(\alpha>10\)，均匀选取 \([n^\alpha,2n^\alpha]\) 内的整数 B，改用 \(b=(B+1)/B\)，网格为 \(|j|\le \lfloor B/n^2\rfloor\)。固定与 B 无关的[统一舍入数据](gamma_cm_dickmanpairround_zh.md)，且 \(|q-\gamma|=o(W_n)\)。有理权重最小公共分母 R 满足依概率收敛
\[
 \frac{\log R}{n^2\log n}\ \longrightarrow\
 \alpha\left(\tfrac12+\frac3{\pi^2}\right).
\]
在 \(\alpha=14\) 时主项系数约为 11.2555。该结论不指定单独的 B。

[可行性证明](gamma_cm_dickmanpairfocus_zh.md)的网格采样误差变为 \(O(n^{10-\alpha})\)，仍趋零。[全正解构造](gamma_cm_dickmanpairmass_zh.md)不变，给出确定性上界。对下界沿用[加强整除式](gamma_cm_dickmanpairmassrank_zh.md)的 k、s 和 \(T_k\)。只计 \(k\ge\epsilon n\)。给定 p，设 \(k_p\) 为它整除 \(d_k=(B+1)^k-B^k\) 的首个正下标，不存在则忽略。实际损失只需计
\[
 \sum_{k\ge\epsilon n}^{n}\sum_{p:k_p=k}
 \min((s+1)v_p(d_k),v_p(T_k))\log p .
\]
满足 \(k_p=k\) 时 \(k\mid p-1\)，故 \(p\nmid k\)。在模 \(p^a\) 下 d 的根至多 k 个，因为模 p 根皆单，由逐层提升即知。因而相应事件的概率至多 \(k(p^{-a}+O(n^{-\alpha}))\)。

对 \(p^a\le n^{3/2}\) 的部分逐样本估计，因各 p 只在一个 k 出现，总量 \(O_\epsilon(n^{3/2}\log n)\)。其余各层概率至多 \(O(n^{-1/2})\)，求和时只需考虑 \(a\le v_p(T_k)\) 的层，每层代价至多 \((s+1)\log p\)。由 \(T_k\) 与 B 无关，期望至多 \(O_\epsilon(n^{-1/2}\sum_k\log|T_k|)=O_\epsilon(n^{3/2}\log n)\)。应用 Markov 不等式再令 \(\epsilon\to0\) 即得结论。
