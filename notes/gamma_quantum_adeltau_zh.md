# 同时指定有限处整除性时的最小增长

设 \(b\ne0,\ a+b\gamma=0\)，按[两伸缩判据](gamma_quantum_twoshifts_zh.md)取 H。记 \(h_n=(n!)^2[x^n]H\)，令
\[
 m_n=h_n\qquad\text{或}\qquad m_n=h_n/(2^n-1),
\]
两种情况分别置 \(r=1,2\)。给每个素数指定非负数 \(\delta_p\)，满足
\[
 R=\exp\Big(\sum_p\delta_p\log p\Big)<\infty.
\]
要求所有 \(m_n\) 为整数且
\(v_p(m_n)\ge\lfloor n\delta_p\rfloor\)。则 H 的半阶增长常数的下确界为
\[
 \inf\tau=4\sqrt{rR}.
\]

## 同时构造

置 \(M_n=\prod_p p^{\lfloor n\delta_p\rfloor}\)，每个乘积有限且 \(M_n\le R^n\)。按[区间构造](gamma_quantum_interval_zh.md)，取 \(T>4rR\)，在 \((0,T/2)\) 内取长度 \(4c\)，满足 \(rR/2<c<T/8\)。对 \(h_n\) 逐阶舍入到 \(M_n(2^n-1)^{r-1}\) 的整数倍，所需的调整系数模长至多
\[
 \frac{M_n(2^n-1)^{r-1}}{4c^n(2^n-1)} .
\]
这仍呈指数衰减。取 T 趋于下端即得上界。

也可以把 \(m_n\) 指定在模 \(M_n\) 的任意整数剩余类中。还允许额外乘上任意 \(\exp(o(n))\) 的整数模数。因此可逐项指定所有
\(m_{pn}\equiv m_n\bmod p^{j(1+v_p(n))}\)
（j 为固定正整数）这样的条件，因为在第 N 步只需模 \(N^j\) 作中国剩余合并。此项可单独使用，若和其他同余并用则须先检查相容性。
## 有理矩行列式的下界

若存在 \(\tau<4\sqrt{rR}\)，则按[平方可积权重表示](gamma_quantum_type_zh.md)，可将 \((-1)^nm_n,\ n\ge1\) 写成
\(\int_0^D t^{n-1}Q(t)\,dt\)，其中 \(Q\in L^2,\ D=\tau^2/(4r)<4R\)。第一种情况取 \(Q=tw(t)\)，第二种情况取 \(Q=t\sum_{j\ge1}2^j w(2^j t)\)。Q 非零，因为所有矩都为零将迫使 H 恒为零。

记 \(s_i=\int t^i Q(t)\,dt\)。有任意大的 N 使
\(\Delta_N=\det(s_{i+j})_{0\le i,j<N}\ne0\)。
事实上若存在最大的可逆阶 l，允许 \(l=0\)，取唯一的首一 l 次多项式 P，使 \(\int t^i P(t)Q(t)\,dt=0\) 对 \(i<l\) 成立。必有最小 \(n\ge l\) 使相应积分非零，否则由多项式稠密性有 \(PQ=0\)。在次数不超过 n 的空间上取基 \(1,\ldots,t^{l-1},P,tP,\ldots,t^{n-l}P\)，对应双线性型分块对角，第二块的反对角元相同且非零，其左上方均为零。因此 \(\Delta_{n+1}\ne0\)，矛盾。

对每个固定有限素数集 S，行列式展开中每一项在 p 处赋值至少
\(\sum_{i<N}((i+\sigma(i)+1)\delta_p-1)=N^2\delta_p-N\)。
故对上述非零整数行列式，
\[
 \log|\Delta_N|\ge N^2\sum_{p\in S}\delta_p\log p-O_S(N).
\]
另一方面，用 \([0,D]\) 上各个次数的首一 Chebyshev 基同步换行换列，得到
\[
 |\Delta_N|\le N!(4\|Q\|_1)^N(D/4)^{N(N-1)} .
\]
令 N 沿非零子列趋于无穷，再扩大 S 到全部素数，得 \(R\le D/4\)，矛盾。

因此可以让矩生成函数在每个有限处都有严格大于一的收敛半径，同时在实端将 H 的增长常数做得任意接近原来的分界，只要所有 \(\delta_p>0\) 且总费用 \(\sum_p\delta_p\log p\) 足够小。
