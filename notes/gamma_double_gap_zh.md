# 同余解之间的间隔

[方盒同余](gamma_double_box_zh.md)的任意解给出整数 \(A\) 及分母 \(S\)，满足
\[
 S\asymp4^k/\sqrt k,\qquad \gamma-A/S\asymp k/16^k
\]
对所有充分大的 \(k\) 一致成立。这使用了盒子上端严格小于 \(31/1020\)。因此存在常数 \(d_0\)，若下标 \(k\) 和 \(k+d,\ d\ge d_0\) 都有解，则两个有理数严格不同，且
\[
 \gcd(S_k,S_{k+d})\le |S_k A_{k+d}-S_{k+d} A_k|\ll4^d .
\]
所以固定步长的连续构造必须避免大公因子。

例如若 \(S_k\) 只取中心二项式 \(\binom{2k}k\) 的正整数倍，则到 \(K\) 为止能成功的下标至多 \(O(\log K)\) 个。确实，记 \(C_k=\binom{2k}k\)，则
\[
 \frac{C_{k+d}}{C_k}
 =\frac{\binom{2k+2d}{2d}\binom{2d}d}{\binom{k+d}d^2},
 \qquad
 \gcd(C_k,C_{k+d})\ge C_k/\binom{k+d}d^2.
\]
由 \(\binom{k+d}d\le(e(k+d)/d)^d\) 可见，存在充分小的固定 \(\eta>0\)，使 \(d_0\le d\le\eta k\) 时此下界与前一上界矛盾。把所有下标按公比 \(1+\eta\) 的区间分组，每组只有有界多个。这项限制允许非常稀疏的成功子列。
