# 多个整数中心消去对数的代价

把[负次矩公式](gamma_log_center_zh.md)的中心换成任意 \(1\le z\le N\)，给以整数权重 \(w_z\)，要求
\[
 \sum_z w_z\log z=0,\qquad A=\sum_z w_z\ne0,\quad M_j=\sum_z w_z z^j .
\]
取整数 \(b>L\)，若正整数 \(D\) 能清除每阶负次矩的加权值，即
\[
 D M_j\frac{(b-1-j)!}{(b-1)!}\in\mathbb Z\quad(1\le j\le L),
\]
则
\[
 \prod_{\sqrt N<p\le (L+2)/2}p\mid DA.
\]
因为对数条件等价于所有素数处 \(\sum w_zv_p(z)=0\)。对上述素数，\(p^2>N\)，于是 \(\sum_{p\mid z}w_z=0\)。取 \(j=2p-2\)，则 \(M_j\equiv A\bmod p\)，而 \(j!\) 整除连续 \(j\) 个整数的乘积。故 \(p\mid DA\)。

特别地，若 \(N=o(L^2)\)，则 \(\log|DA|\ge(1/2-o(1))L\)。当 \(A=D=1\)，中心必须达到至少 \((1/4-o(1))L^2\) 的尺度。该结果只限制逐项清分母。最终求和中的跨阶相消仍有可能绕开这一条件。
## 同时检测素数的高次幂

更强地，对每个 \(\sqrt N<p\le L/2\) 有
\[
 v_p(DA)\ge \left\lfloor L/(2p)\right\rfloor .
\]
令 \(h=\lfloor L/(2p)\rfloor\)，取 \(s=\lceil hp/(p-1)\rceil\)，置
\[
 P(X)=X^{s(p-1)}
 \sum_{i=0}^{h-1}\binom{s+i-1}i(1-X^{p-1})^i .
\]
最低次数至少 \(hp\)，最高次数不超过 \(hp+(p-2)+(h-1)(p-1)<2hp\)。

若 \(p\mid z\)，则 \(P(z)\equiv0\bmod p^h\)。否则把 \((1-t)^{-s}\) 在 \(t=1-z^{p-1}\) 处截断，得到 \(P(z)\equiv1\bmod p^h\)。故
\[
 DA\equiv\sum_z D w_z P(z)\equiv0\bmod p^h .
\]
第二个同余由每一阶均有 \(p^h\mid j!\mid DM_j\) 得到。若 \(N=O(L)\)，则素数定理给出
\[
 \log |DA|\ge(1/4-o(1))L\log L .
\]
同样地若 \(N\le L^{2-\delta}\)，则首项至少为 \((\delta/4-o(1))L\log L\)，其中 \(0<\delta<2\)。
## 零矩情形的精确最小范围

现要求 \(M_1=\cdots=M_L=0,\ A=1\)。设 \(p\) 是不超过 \(L+1\) 的最大素数，则对充分大的 \(L\)，最小的 \(N\) 恰为 \(p^2\)。下界用 \(j=p-1\) 即得。上界先在 \(1,\ldots,L+1\) 取 \(\nu_i=(-1)^{i-1}\binom{L+1}i\)，由有限差分总质量为 1，前 \(L\) 个正次矩为零。乘法卷积 \(2\nu-\nu*\nu\) 保留这些条件且对数矩为零，因此 \(N=(L+1)^2\) 足够。

## 更强的满射结论

置 \(N=p^2,\ r=\lfloor N/(L+1)\rfloor\sim L\)。列向量
\[
 V(n)=\big(\binom n0,\ldots,\binom nL,\ (v_q(n))_{q\le N,\ q\text{ 素}}\big),\qquad 1\le n\le N
\]
在整数上张成整个整数格。取目标 \((1,0,\dots,0)\) 即给出所求权重，因为二项式基与幂基在有理数上等价。

由 Smith 标准形只需对每个素数 \(\ell\) 证明模 \(\ell\) 满射。设
\(F(X)=\sum_{j=0}^L c_j\binom Xj\)
在 \(1,\ldots,N\) 上模 \(\ell\) 等于素数赋值的线性组合。对 \(1\le s\le r\)，则 \(F(sx)=F(s)+F(x)\) 在 \(x=1,\ldots,L+1\) 成立。由连续节点上的有限差分，该式在所有整数上成立。取 \(x=0\) 得 \(F(s)=0\)，从而
\[
 F(sx)=F(x)\qquad(1\le s\le r,\ x\in\mathbb Z).
\]

若 \(\ell\le r\)，令 \(\ell^h>L\)，则由 Lucas 同余，\(F(x)=F(\ell^h x)=F(0)\)，而 \(F(1)=0\)。

若 \(r<\ell\le L+1\)，则 \(\ell\le p\)，且 \(L<2\ell-2\) 对充分大 \(L\) 成立。由 Lucas 同余，\(F\) 模 \(\ell^2\) 为周期，\(F(\ell x)\) 关于 \(x\) 模 \(\ell\) 为至多一次。由 \(F(2\ell)=F(\ell)\) 得 \(F(\ell x)=F(0)\)，再由 \(F(\ell^2)=2F(\ell)\) 得 \(F(0)=0\)。模 \(\ell\) 的乘法群由 \(1,\ldots,r\) 生成，因为它们占一半以上。模 \(\ell^2\) 它们还生成 \(1+\ell=2((\ell+1)/2)\)，故生成全部单位。于是 \(F\) 在单位上也为零。

最后若 \(\ell>L+1\)，考虑模 \(\ell\) 由 \(1,\ldots,r\) 生成的乘法子群。若 \(\ell\le 2r\)，该子群的元素个数大于 \((\ell-1)/2\)，因而为整个乘法群。若 \(\ell>2r\)，该子群至少包含 \(1,\ldots,2r\) 中所有合数和 1，因素数定理个数超过 \(L\)。两种情形均得到 \(L+1\) 个互异剩余类，每个能由小因子的正整数乘积表示。在这些代表上 \(F\) 均为零，所以 \(F\) 为零多项式。

以上三种情形都由有限差分得到所有 \(c_j=0\)。取 \(n=q\) 得赋值系数亦为零，证毕。[Hermite 标准形核验](verify_gamma_log_grid.py)另检查了 \(1\le L\le40\)。


