# 有理幂逼近指数的最小高度

取 \(L=\operatorname{lcm}(1,\ldots,N)\)，\(M=L^2\)。对既约正有理数 \(u/v\) 记 \(h(u/v)=\log\max(u,v)\)。令 \(H_N=(2+o(1))N^2\) 为给定正实序列。则
\[
 \min\{h(z): z\in(\mathbb Q_{>0})^L,\ |\log z-1|\le e^{-H_N}\}
 =(1+o(1))LN^2 .
\]

## 一对逼近所给出的上下界

用[对角逼近](gamma_auxiliary_error_zh.md)中的 \(A_n,B_n,D_n\)，令 \(x=1/L\)，
\(p_n=D_n L^n A_n(x),q_n=D_n L^n B_n(x)\)。
这是两个正整数。对 \(n\asymp N\)，有
\[
 \log q_n=n\log L+O(N\log N),\qquad
 |p_n/q_n-e^x|\le \frac{6x^{2n+1}}{(2n+1)D_n^2}.
\]
误差界由对数导数公式积分并用均值定理得到。\(A_n(t)\le e^{t/2}\)，\(B_n(t)\ge1-t/2\) 对 \(0\le t\le1\) 成立。相邻逼近在 \(e^x\) 异侧，源于对数误差的严格交错性。

固定 \(0<\delta<1\)。取 \(n=\lceil(1+\delta)N\rceil\) 时，\(z=(p_n/q_n)^L\) 满足精度要求，且 \(h(z)\le(1+\delta+o(1))LN^2\)。反过来，若 \(z=(u/v)^L\) 合格且 \(h(z)\le(1-\delta)LN^2\)，则 \(|u/v-e^x|\le 3e^{-H_N}/L\)。取 \(n=\lfloor(1-\delta/2)N\rfloor\) 及其后一项，至少一个 \(j\) 满足 \(p_j/q_j\ne u/v\)。于是
\[
 e^{-(2-3\delta/2+o(1))N^2}\le
 \frac1{v q_j}\le |u/v-p_j/q_j|\le e^{-(2-\delta+o(1))N^2},
\]
矛盾。令 \(\delta\to0\) 即得。

## 在同一 Gamma 网格上的成本

对[一致权重](gamma_auxiliary_uniform_zh.md)里的 \(C_N\) 有
\[
 h(C_N)=(1+o(1))\frac{M 2^N}N\log M .
\]
事实上，\(j\mid M\)，\(M/j+1\) 不含任何不超过 \(N\) 的素因子，因为 \(L\mid M/j\)。不同 \(j\) 的这些整数互素，公素因子必整除两个下标之差。又
\[
 C_N=\prod_j(M/j+1)^{m_j}\prod_j(j/M)^{m_j}.
\]
第一部分中正指数贡献的对数为 \(\sum_{j\text{ 奇}} |m_j|\log(1+M/j)\)，负指数的绝对贡献取偶数下标。这两项都渐近于 \(M2^N\log(M)/N\)，由二项分布集中在 \(N/2+O(N^{2/3})\) 且奇偶质量各半可知。第二部分中 \(\prod j^{m_j}\) 的高度至多 \(\sum |m_j|\log N\)，而 \(M^{-\sum m_j}=M^{-M H_N^{\rm harm}}\) 的高度为 \(M H_N^{\rm harm}\log M\)，其中 \(H_N^{\rm harm}\) 表示调和数。这两项均为低阶。

因 \(1-\log C_N=\exp(-(2+o(1))N^2)\)，同样精度的有理幂可以取得更小高度。限制到原先的有理网格会显著增加成本。

## 任意固定非零有理目标

对 \(c\in\mathbb Q^\times\)，把条件换为 \(|\log z-c|\le e^{-H_N}\)，则最小高度为
\[
 L\left(H_N/2+O_c(N)\right).
\]
反转 \(z\) 可设 \(c=a/b>0\)，其中 \(a,b\) 为固定正整数。记 \(s_n=\log D_n+n\log L\)。在 \(x=c/L\) 处用 \(D_n(bL)^n\) 清分母，得到整数 \(p_n,q_n\)。当 \(N/2\le n\le 2N\) 时有常数 \(K=K(c)>0\) 使
\[
 \max(\log p_n,\log q_n)\le s_n+KN,\qquad
 L|\log(p_n/q_n)-x|\le\exp(-2s_n+KN).
\]
相邻的 \(s_n\) 差为 \(\log((4n+2)L)=O(N)\)。上界取首个 \(s_n\ge H_N/2+KN\) 即可。对下界，用同一个 \(n\) 和 \(n+1\) 中与 \(u/v\) 不同的一项，得
\[
 \frac{1}{vq_j}\le 6e^{-H_N}/L,\qquad
 \log v\ge H_N/2-O_c(N).
\]

取[同格点乘积](gamma_auxiliary_uniform_zh.md)的 \(x_N=-\log P_N\)，有 \(|x_N-\gamma|\le\exp(-2N\log L+O(N\log N))\)。若 \(\gamma\) 有理，则对 \(H_N=2N\log L-2N\log N\)，把目标换成 \(x_N\) 后上述估计仍成立。因为目标变化量由显式积分上界知为 \(o(e^{-H_N})\)，夹在精度参数 \(H_N\pm1\) 的两道最小值之间。于是若对应最小高度除以 \(L\) 后与 \(H_N/2\) 的差除以 \(N\) 无界，即推出无理性。
