# 从 1000 阶到 1150 万阶的统一间距

令 \(B_n=\operatorname{lcm}(1,\ldots,2n)\)，取[配对对数逼近](gamma_fredholm_centered_dichotomy_zh.md)中的整数向量和乘积 \(A_n\)，以及[对称乘积](gamma_fredholm_centered_zh.md) \(P_n\)。在[分段检查](verify_gamma_centered_blocks.py)的 24 个区间 \([a,b]\) 中，对每个 \(a\le n\le b\)，有
\[
 \min\{|\gamma-\log A_n|,|\log(P_n/A_n)|\}>\frac{1}{2^{21}B_b}.
\]
这些区间无空隙覆盖 \(1000\le n\le11500000\)。不等式同时适用于每个 \(\sum |c_j|\le nB_n\) 的整数向量。

## 端点计算

取 \(s=2^{33219682}\)，用 Arb 区间算术确定 \(h=\lfloor s\gamma\rfloor\)，再令 \(v=hB_b\bmod s\)。逐段核验
\[
 \min(v,s-v-B_b)>2^{-20}s,\qquad
 B_a^2>2^{26} b^4 B_b .
\]
第一式保证 \(\|B_b\gamma\|_{\mathbb R/\mathbb Z}>2^{-20}\)。因 \(B_n\mid B_b\)，故任何 \(t/B_n,\ t\in\mathbb Z\) 距离 \(\gamma\) 都大于 \(2^{-20}/B_b\)。

## 转移到乘积

由 \(\left|\log((1+x)/(1-x))-2x\right|\le2|x|^3\) 对 \(|x|\le1/2\) 成立，得
\[
 \left|\log A_n-\frac2{B_n}\sum j c_j\right|
 \le\frac{2n^4}{B_n^2}.
\]
对 \(P_n\) 使用 Gamma 对数展开，因 \(\zeta(k)<2\) 对 \(k\ge3\) 成立及 \(\sum|B_nw_{n,j}|\le n B_n\)，有 \(|\log P_n-\gamma|\le4n^4/B_n^2\)。两项之和至多为 \(6b^4/B_a^2\)，由第二式即得结论。

此次计算的 24 个区间全部通过。第一式左边除以 \(s\) 再乘 \(10^6\) 后向下取整，最小值为 5243，出现在 \([3001,4500]\)。区间检查仍为有限结论。对无穷多个 \(b\) 直接要求 \(\|B_b\gamma\|>2^{-20}\) 是比无理性更强的额外假设，不能由有限结果外推。
