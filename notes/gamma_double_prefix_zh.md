# 二重极点与非负部分和

令
\[
 F(n)=\int_0^\infty\frac{x\,d\mu(x)}{(x+n^2)^2}
 =\log n+\gamma-\frac n2\zeta(2)-A_n,\quad
 A_n=U(n)-\frac n2 B(n).
\]
这里 \(U,B\) 见[二进分母](gamma_double_twos_zh.md)，积分公式见[二重极点](gamma_double_binet_zh.md)。有 \(F(n)\sim 1/(120n^4)\) 且 \(F(n)-F(n+1)\sim1/(30n^5)\)，由 \(\int x\,d\mu=1/120\) 及支配收敛即得。

取 \(M=2^k\)，任意正整数 \(S\)，在 \(1,\ldots,M\) 上取整数权重 \(w_n\)。记 \(W_i=\sum_{n\le i}w_n\)，要求 \(W_i\ge0,\ W_M=S\)。要消掉一次矩和对数，等价于
\[
 \sum_{i<M} W_i=MS,\qquad
 \sum_{i<M}W_i\log(1+1/i)=S\log M .
\]
此时 \(A=\sum w_n A_n\in\mathbb Q\)，且
\[
 S\gamma-A=S F(M)+\sum_{i<M}W_i(F(i)-F(i+1))>0.
\]
若只要求 \(A\) 有理，以上差值的最小值为
\[
 (1+o(1))\,\frac{S\log^5 M}{30M^4}
\]
对所有 \(S\ge1\) 一致成立。

## 下界

令 \(a=\log M/M,\ \ell_i=\log(1+1/i)\)。对固定 \(\epsilon>0\) 及一切充分大的 \(M\)，
\[
 F(i)-F(i+1)\ge (1-\epsilon)(5a^4\ell_i-4a^5)/30 .
\]
对于充分大的 \(i\)，用渐近式和 \(x^5\) 的切线不等式；对于其余有限个 \(i\)，右侧趋于零。加权求和即得。

## 构造

给定 \(\eta>0\)，取[相邻收敛分数](gamma_forest_optimal_zh.md)给出的两个有理数
\(p_1/q_1=2^a/3^b,\ p_2/q_2=3^d/2^c\)，均在 \((1,1+\eta)\) 且 \(ad-bc=1\)。取两类区间分别 \(Skd,Skb\) 个，每个区间形如 \([q_j z,p_j z)\)，其中 \(z\) 为正整数。在每个区间上给 \(W_i\) 加 1。对数和自动为 \(S\log M\)。

写 \(h_j=p_j-q_j,\ X=M/\log M\)。先把每个 \(z\) 设为实数 \(X\log(p_j/q_j)/h_j\)。总长度为 \(MS\)，所有端点在 \([(1-O(\eta))X,(1+O(\eta))X]\)。接着对两类 \(z\) 的总和分别取整。两种长度 \(h_j\) 互素，因为共同素因子将使 2 和 3 的幂满足行列式为 1 的两条乘法关系，从而 2 与 3 均同余于 1，矛盾。故可用有界的整数调整使总长度精确为 \(MS\)，再将每一类的整数总和均分给其区间，单个 \(z\) 只改变 \(O_\eta(1)\)。所有区间仍贴近 \(X\)。代回正误差并令 \(\eta\downarrow0\) 即证。

