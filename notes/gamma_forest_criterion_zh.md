# 只用正整数和有理数的有限判据

令 \(S\ge3\)，取
\(M=S\lceil\sqrt{\lceil\log_2 S\rceil}\rceil\)。
找非负整数 \(W_1,\ldots,W_{M-1}\)，满足
\[
 \prod_{n<M}((n+1)/n)^{W_n}=M^S,\qquad
 A=S(H_M-1/(2M))-\sum_{n<M}\frac{2n+1}{2n(n+1)}W_n\in\mathbb Z,
 \qquad S\sum_{n<M}\frac{W_n}{n^3}\le 192 .
\]
则 \(\gamma\) 无理等价于上述条件对无穷多个 \(S\) 有解。每个 \(W_n\le192 n^3/S\)，故单次问题有限。乘积条件可写成素数赋值组成的齐次等式。

事实上由[梯形公式余项](gamma_forest_prime_zh.md)
\[
 \frac1{48}\sum_{n<M}\frac{W_n}{n^3}\le
 S\gamma-A\le\frac S{12M^2}+\frac16\sum_{n<M}\frac{W_n}{n^3}.
\]
左端严格正，因为乘积条件排除零向量，右端至多 \(33/S\)。这证明充分性。

若 \(\gamma\) 无理，取从下方逼近的连分数收敛分数 \(a/b\)，记 \(t=b(b\gamma-a)\in(0,1)\)，取 \(j=\lceil 1/\sqrt t\rceil\)。则 \(S=jb,\ A=ja\) 满足
\(1\le S(S\gamma-A)<4\)。由[最小支撑渐近式](gamma_forest_optimal_zh.md)，可用下标至多
\((1+o(1))S\sqrt{\log S/6}\)
的非负部分和实现，余下位置补 \(S\)。由上式左边即得要求的第三条。

[非二次幂测试](check_gamma_forest_prime.py)另以 \(M=24576\) 和比值 \(256/243,9/8\) 复核了最小支撑证明中端点集中的做法，得到 \(S=30000,A=17316\)。该测试只检查构造步骤，未把这个样本计作第三个条件的证书。

[判据的十组核验](verify_gamma_forest_criterion.py)对 \(S=570,596,693,719,816,939,1729,3037,7233,11701\) 给出满足三条条件的整数权重。最后一组 \(A=6754,\ M=46804\)，带权和小于 \(35.522\)。样本的 \(S\) 借助已知小数近似筛选，验证仅用整数及有理数，有限结果不能推断无穷多解。
