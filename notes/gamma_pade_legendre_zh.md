# 在特定阶数用移位 Legendre 多项式计算 Binet 修正

设 \(p\) 是奇素数，\(a\ge1,\ P=p^a,\ d=(p-1)/2,\ r=dP-1\)。取[Binet 积分的 Padé 修正](gamma_pade_binet.md) \(F(N)\)，阶数为 \(r\)，其中 \(N\) 是正整数。则在 \(\mathbb Q_p\) 中
\[
 F(N)\equiv
 \begin{cases}
  2H_{P-1}/p & p\nmid N,\\
  -2H_{P-1}/p & p\mid N
 \end{cases}\pmod {p\mathbb Z_p}.
\]
因此两次取样 \(N,2N\) 的差是 \(p\) 进整数，且被 \(p\) 整除。它们的整数仿射组合保留同一主项。

## 从 Bernoulli 矩到稀疏矩

记 \(U_j=(-1)^{j-1}B_{2j}/(2j)\) 对 \(j\ge1\)。用
\[
 V_j=\begin{cases}
 -(-1)^j/(p l)&j=d l,\\
 0& d\nmid j
 \end{cases}
\]
替换 \(U_j\)，则 \(U_j-V_j\in\mathbb Z_p\)。

具体地，令 \(b=2j,\ w=v_p(b)\)。由幂和公式
\[
 B_b=\lim_{k\to\infty}p^{-k}\sum_{u=0}^{p^k-1}u^b .
\]
对 \(k\ge1\) 的相邻归一化幂和作差，展开 \((u+t p^k)^b\)，其中 \(0\le t<p\)。一次项含 \(\sum t=p(p-1)/2\)，故赋值至少 \(w\)。次数 \(i\ge2\) 的项赋值至少 \(w-v_p(i)+(i-1)k-1\ge w\)。于是 \(B_b\) 模 \(p^w\mathbb Z_p\) 等于第一层归一化和。非零剩余类的代表可换成对应的 \(p-1\) 次单位根，因为换前后 \(b\) 次幂之差被 \(p^{w+1}\) 整除。所得和为 \((p-1)/p\) 或零，依 \(p-1\mid b\) 与否而定，证得替换公式。

对矩 \(U\)，令 \(Q(t)=1+\sum_{j=1}^r q_jt^j\) 满足
\[
 \sum_{j=1}^r q_j U_{i+j}=-U_i,\qquad 1\le i\le r .
\]
矩阵及右端乘 \(p^{a+1}\) 后，矩阵模 \(p\) 只有 \(i+j=dP\) 的反对角线非零，右端为零。对 \(V\) 亦然。两组解都在 \(p\mathbb Z_p\) 中，且逐项之差被 \(p^{a+1}\) 整除。写 \(z=-N^2\)，
\[
 F(N)=-\frac{\sum_{j=1}^r q_j\sum_{l=1}^j U_l z^{j-l}}{Q(z)}.
\]
分母为单位。因 \(l\le r\) 时矩的赋值至少 \(-a\)，故同时替换矩和解使整个分数改变至多一个 \(p\mathbb Z_p\) 中的数。

## 计算稀疏矩的修正

置 \(n=P-1\)，
\[
 R(X)=\frac1{n!}\left(\frac d{dX}\right)^n X^n(1-X)^n
 =\sum_{j=0}^n(-1)^j\binom nj\binom{n+j}j X^j .
\]
稀疏矩对应的解多项式为 \(R((-1)^d t^d)\)。对 \(d\nmid i\) 方程自动成立，\(i=d l\) 时归结为 \(\int_0^1 x^{l-1}R(x)dx=0\)，其中 \(1\le l\le n\)，由分部积分成立。将解代入，修正为
\[
 \frac{S(X)}{pR(X)},\qquad X=N^{p-1},\qquad
 S(X)=\int_0^1\frac{R(x)-R(X)}{x-X}dx.
\]
因 \(n\) 为偶数，\(R(1-X)=R(X), S(1-X)=-S(X)\)。分部积分后作有理函数延拓，
\[
 \int_0^1 x^{w-1}R(x)dx=\frac1w\prod_{j=1}^n\frac{j-w}{j+w}.
\]
比较 \(w=0\) 处常数项得 \(S(0)=-2H_n\)。

若 \(X\in p\mathbb Z_p\)，记 \(R_j=[X^j]R\)，对 \(1\le j\le n\) 有
\[
 v_p(R_j)=a-v_p(j)
\]
因为 \(\binom{P+j-1}j=(P/j)\prod_{k=1}^{j-1}(1+P/k)\)，另一二项式为单位。故 \(R(X)-1\in p^{a+1}\mathbb Z_p\)。对 \(i\ge1\)，
\[
 [X^i]S=\sum_{j>i}R_j/(j-i).
\]
由于 \(v_p(j),v_p(j-i)\le a-1\) 且两者较小值至多 \(v_p(i)\)，系数赋值至少 \(1-v_p(i)\)。于是 \(S(X)-S(0)\in p^2\mathbb Z_p\)。又 \(v_p(H_n)\ge1-a\)，除以 \(R(X)\) 后结论不变。若 \(p\nmid N\)，则 \(1-X\in p\mathbb Z_p\)，以反射完成证明。

[精确核验](check_gamma_pade_legendre.py)对 \(p=3,\ a=1,2,3,4\)，\(p=5,\ a=1,2\) 及 \(p=7,11,13,\ a=1\)，逐个检查 \(1\le N\le p+1\)。这计算了单一素数处的主项，尚无全部素数的分母上界。
