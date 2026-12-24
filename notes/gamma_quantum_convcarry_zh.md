# 量子联络卷积系数的二项式主项与首个例外剩余类

在[射影直线的量子联络](gamma_quantum_line_zh.md)中，改变 Frobenius 斜率的系数含有乘积 \(I(\pi_p t)I(\pi_pt^p)\)。取 \(p\ge5,\ \pi_p^{p-1}=-p\)，写 \(n=pm+r,\ 0\le r<p\)。则
\[
 [t^{2n}]I(\pi_pt)I(\pi_pt^p)=
 \frac{\pi_p^{2n}}{(n!)^2}R_n,\qquad
 R_n=\sum_{j=0}^m\left(\frac{n!}{(n-pj)!p^j j!}\right)^2.
\]
令 \(F(k)=\prod_{1\le i\le pk+r,\ p\nmid i}i\)，\(g(k)=(F(0)/F(k))^2\)。定义
\[
 U_m=\frac{g(m)R_n}{\binom{2m}m}
 =\sum_{l=0}^m(\Delta^l g)(0)
 \binom ml \frac{m_{\underline l}}{(2m)_{\underline l}}.
\]
该式由 \(g(m)R_n=\sum_k\binom mk^2 g(k)\)、Newton 展开与 Vandermonde 求和得到。取 \(m=0\) 时右边为 1。

## 差分的整除性

\(g(k+1)=g(k)B(k)\)，其中
\[
 B(k)=\prod_{i=1}^{p-1}(i+p(k+\mathbf1_{i\le r}))^{-2}.
\]
令 \(b=B-1\)。常数系数被 \(p\) 整除，次数 \(j>0\) 的系数赋值至少为 \(j\)，在 \(1\le j\le p-2\) 时至少为 \(j+1\)，因为模 \(p\) 有 \(\prod(i+X)^{-2}=(X^{p-1}-1)^{-2}\)。故
\[
 v_p(\Delta^i b(k))\ge\min(i+1,\max(i,p-1)).
\]
由 \(\Delta g=g b\) 的差分乘积公式归纳，
\[
 v_p(\Delta^l g(k))\ge l-\lfloor l/p\rfloor .
\]
确实将 \(l-1\) 分成 \(j+i\)，\(b\) 的部分若 \(i<p-1\) 贡献 \(i+1\)，否则 \(l\ge j+p\)，取整项补偿少的一次。

令 \(W_p=((p-1)!+1)/p,\ H_r^{(s)}=\sum_{i=1}^r i^{-s}\)，记
\[
 A_r=4(W_p-H_r^{(1)})^2+2H_r^{(2)} .
\]
则 \(\Delta^2g(0)\equiv p^2 A_r\bmod p^3\)。事实上 \(b(0)\equiv2p(W_p-H_r^{(1)})\bmod p^2\)。在 \(B(1)/B(0)\) 中展开各项，利用 \(\sum_{i=1}^{p-1}i^{-1}=0\bmod p^2\) 及 \(\sum_{i=1}^{p-1}i^{-2}=0\bmod p\)，得到 \(b(1)-b(0)\equiv2p^2H_r^{(2)}\bmod p^3\)，再用 \(\Delta^2 g(0)=b(1)-b(0)+b(1)b(0)\)。

## 例外的位置

令 \(a=v_p(2m-1)\)，对 \(m\ge2\) 定义 \(e_l=\max_{0\le j<l}v_p(2m-j)\)。按每个 \(p^h\) 的倍数计数，分母和分子两个等长连续整数段内的个数相差至多 1，故 \(v_p((2m)_{\underline l}/m_{\underline l})\le e_l\)。

若对全部 \(3\le l\le m\) 有
\[
 e_l\le l-\lfloor l/p\rfloor-3+\max(2,a),
\]
则由上面两个估计相减，全部这些项的赋值至少为 \(3-\max(2,a)\)。还可只取 \(e_l\) 定义中的奇数 \(j\)，因为任意一层 \(p^h\) 若只有偶数位置被该素数幂整除，则每个此类位置都有 \(m-j/2\) 在分子中配对，不能产生分母损失。

第一项 \(l=0\) 为 1，\(l=1\) 为 \(\Delta g(0)/2\)，\(l=2\) 为
\[
 \Delta^2g(0)\frac{m(m-1)^2}{4(2m-1)}.
\]
所以在上述条件下，记 \(\delta=v_p(R_n)-v_p\binom{2m}m\)，有

* \(a<2\) 时，\(\delta=0\)。
* \(a=2\) 时，\(\delta>0\) 当且仅当 \((2m-1)/p^2\equiv-A_r/32\bmod p\)，否则 \(\delta=0\)。
* \(a>2,\ A_r\not\equiv0\bmod p\) 时，\(\delta=2-a\)。

## 例外比例

对固定 \(r\) 且 \(A_r\not\equiv0\bmod p\)，当 \(1\le m\le X\) 时，\(\delta\ne0\) 的比例的上、下极限都在 \(2/p^3+O(p^{-4})\) 范围。两类主要例外分别由模 \(p^3\) 的两个不同剩余类给出。其余例外必须有奇数 \(3\le j<m\) 使
\[
 p^{j+1-\lfloor(j+1)/p\rfloor}\mid 2m-j.
\]
对每个 \(j\) 仅一个剩余类，指数至少为 4，且每个指数至多出现两次。由 \(2m-j\le2X\)，仅 \(O(\log X)\) 个 \(j\) 需计入，故总上密度至多 \(2p^{-4}/(1-p^{-1})\)。

对所有 \(p\ge5\)，至少一个 \(r\) 满足非零条件。若 \(p\nmid W_p\) 取 \(r=0\)，否则 \(r=1\) 时 \(A_1\equiv6\bmod p\)。这里比较的是斜率改变后的卷积系数，还没有建立实端到有限处的比较定理。

[精确整数检验](check_gamma_quantum_convcarry.py)在 \(2\le m\le200\) 及所有 \(0\le r<p\) 上，按上述充分条件检验 \(p=5,7,11,13\) 分别为 991、1393、2189、2587 项，总数 7160。
