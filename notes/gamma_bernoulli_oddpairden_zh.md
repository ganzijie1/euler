# 原始截断的两阶分母

记 \(D_n=\operatorname{den}(A'_n)\)，\(\delta=\log(729/16)\)。对[总阶截断](gamma_bernoulli_oddtriangle_zh.md)，任意充分大的 \(n<k\) 有
\[
 \operatorname{lcm}(D_n,D_k)\gg
 \frac n{\log n}\exp(\delta n-(k-n)\log16).
\]
这是因为 \(A'_k-16^{k-n}A'_n=16^{k-n}E_n-E_k\) 严格为正且上界为 \(16^{k-n}E_n\)，其中 \(E_n=16^n\gamma-A'_n\)。正性由 \(E_{n+1}/E_n\to16/729<1\) 得到。

若 \(0\le c<\delta/2\)，满足 \(\log D_n\le cn\) 的连续两个成功阶数必须满足
\[
 k\ge\frac{\log729-c}{\log16+c}n+
 \frac{\log n-\log\log n-O(1)}{\log16+c}.
\]
特别地 \(\limsup\log D_n/n\ge\delta/2\)。若 \(\gamma\) 有理，另有对每个充分大 \(n\) 都成立的 \(\log D_n\ge\delta n+\log n-\log\log n-O(1)\)。两阶估计没有排除稀疏成功。
