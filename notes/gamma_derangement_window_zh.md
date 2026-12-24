# 单个加权逼近的剩余参数范围

沿用[二项式加权逼近](gamma_derangement_bridge_zh.md)。固定 \(0<\epsilon<1/6\)，对充分大的 \(n\)，若最简分数 \(a/b=A_{n,k}/B_{n,k}\) 满足
\[
 |b\gamma-a|\le1,
\]
则必有
\[
 (1/6-\epsilon)n\log n < k < (1+\epsilon)n\log n .
\]
且每个 \(n\) 最多有 \(O(\log n)\) 个可能的 \(k\)。尚未排除这个范围内的孤立参数。

## 一致误差下界

[积分估计](gamma_derangement_bridge_zh.md)中对任意 \(k\ge0\) 都有 \(B_{n,k}/D\le e^{2\sqrt n}\)。实积分仅取 \(l=0,\ \sqrt n\le x\le\sqrt n+1\)，得下界 \(e^{-2\sqrt n-O(\log n)}\)，留数修正为 \(O(1/n!)\)。因此 \(a/b-\gamma\ge e^{-4\sqrt n-O(\log n)}\)，有 \(\log b\le4\sqrt n+O(\log n)\)。

## 参数上界

由[调和数分母整除关系](gamma_derangement_triples_zh.md)，
\[
 (1-o(1))k\le \log L_n+\log b+n\log(n+k)+2\sqrt n
\]
对 \(k\to\infty\) 成立，因为 \(D=\prod_{j=1}^n(k+j)\)。这里 \(\log\operatorname{den}(H_k)\sim k\) 可直接证明。固定 \(J\)，在各区间 \(k/(i+1)<p\le k/i,\ 1\le i\le J\)，充分大的素数满足 \(pH_k\equiv H_i\not\equiv0\bmod p\)。用素数定理再令 \(J\to\infty\) 即得下界，上界用 \(L_k\)。因 \(k/\log(n+k)\) 递增，上式排除 \(k\ge(1+\epsilon)n\log n\)。

## 参数下界

由[七维估计](gamma_derangement_rank_zh.md)可假设 \(k\ge n\)。在 \(n\le k\le2n\log n\) 内，改用 \(\widetilde P=P-H_kQ\)。微分系统不变，低次线性无关性不变。在抽屉原理中取 \(m=\lfloor(n-11)/6\rfloor\)，用 \(D_*=L_{n+m}\) 即可，因为[调和差公式](gamma_derangement_triples_zh.md)对每一项分别成立。卷积整系数的对数现在为 \(O(n\log\log n)\)，由 \(\binom{k+j}j\le\binom{k+n}n\) 得到。递推矩阵高度为 \(n^{3+o(1)}\)。因此原证明中对任一非零整数关系行的高度下界为
\[
 \log H\ge (1/6-o(1))n\log n .
\]
代入 \(b\widetilde P(1)+(bH_k-a)Q(1)=0\)，乘 \(L_k\) 后关系高度的对数至多 \(\log b+(1+o(1))k+O(\log n)\)，遂得下界。

最后用有界多个 \([K,5K/4]\) 覆盖剩余范围，应用[三元组间距](gamma_derangement_triples_zh.md)即得计数结论。[精确核验](verify_gamma_derangement_triples.py)覆盖 640 组调和差与矩阵递推及 4200 个正行列式。
