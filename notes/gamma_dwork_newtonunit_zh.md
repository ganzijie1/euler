# 筛去 p 倍数的整数乘积，牛顿级数及同时选根

令 \(p\ge5\) 为素数，\(U_m=\prod_{1\le j\le pm,p\nmid j} j\)，\(C=(p-1)!\)，
\[
 R_n=\prod_{j=0}^{n-1}\left(\prod_{r=1}^{p-1}(pj+r)\right)^{(-1)^{j+1}\binom{n-1}j},\quad n\ge2 .
\]
于是有同一个对数级数的两个极限
\[
 -\log C+\sum_{n\ge2}\frac{\log R_n}n=(p-1)\gamma+\log p,\qquad
 -\log_p C+\sum_{n\ge2}\frac{\log_p R_n}n=(p-1)\gamma_p .
\]

## 证明

实处用 Frullani 积分可得
\[
 \log R_n=\sum_{r=1}^{p-1}\int_0^\infty e^{-rt}(1-e^{-pt})^{n-1}\frac{dt}{t}>0.
\]
非负项求和后，对每个 r 得
\[
 \int_0^\infty e^{-rt}\left(\frac p{1-e^{-pt}}-\frac1t\right)dt
 =\log(r/p)-\psi(r/p).
\]
最后一步也可将括号换元后用分部积分验证，或用 digamma 标准积分。求和并用 Gamma 乘法公式即得。由置换 \(u=e^{-pt}\) 得 \(\log R_n=O_p(n^{-1/p})\)，因为 \(1/(-\log u)\le1/(1-u)\)，余下为 Beta 积分。故实尾项至多 \(O_p(N^{-1/p})\)。

局部端置 \(F(m)=\log_p U_m\)。其一阶差分为 \(\sum_r\log_p(pm+r)\)。于是 \((-1)^n\Delta^n F(0)=\log_p R_n\)。展开 \(\log_p(1+pj/r)\)，对每个幂次 k 作 \(n-1\) 次差分；\(k<n-1\) 时为零，其他项含 \((n-1)!\)。从而
\[
 v_p(\log_p R_n)\ge n-1-\lfloor\log_p(n-1)\rfloor+v_p((n-1)!).
\]
这里用 \(k-v_p(k)\ge k-\lfloor\log_p k\rfloor\)。且 \(R_n\equiv1\bmod p\)，故同一估计适用于 \(R_n-1\)。牛顿级数 \(\sum_n\binom zn\Delta^n F(0)\) 在闭单位圆盘上逐系数的最大范数收敛，因为除去 \(n!\) 后的赋值仍线性趋向正无穷。按整数插值及[原先的局部极限](gamma_dwork_branch_zh.md)，负导数给出第二个等式。截到 N 后误差赋值至少 \(N-O(\log N)\)。

## 两端的根来自同一嵌入

取 \(a=\lfloor\log_p N\rfloor\)，\(M=1+(p-1)p^{3N},\ d=p^a M\)。对每个 \(2\le n\le N\)，取整数 \(b_n\) 使
\[
 b_n\equiv d/n\bmod p^{a+N}\quad\text{在 }\mathbb Z_p\text{ 中},\qquad
 |b_n-d/n|\le p^{a+N}/2 .
\]
于是 \(b_n/d\) 在实处与 \(1/n\) 相差 \(O(p^{-2N})\)，在局部相差属于 \(p^N\mathbb Z_p\)。令
\[
 X_N=C^{-(p-1)}\prod_{n=2}^N R_n^{(p-1)b_n/d}
\]
在实处取正根。则
\[
 X_N\to p^{p-1}e^{(p-1)^2\gamma},\qquad
 \iota_p(X_N)\to\exp_p((p-1)^2\gamma_p).
\]

这里 \(\iota_p\) 为对全部 N 固定的代数闭包嵌入。实极限由上面的误差估计及 \(\sum_{n\le N}\log R_n=O_p(N)\) 得到。对局部端，代数数 \(X_N^d\) 是有理数，模 p 为 1，且
\[
 \frac1d\log_p X_N^d=(p-1)(-\log_p C+\sum_{n=2}^N (b_n/d)\log_p R_n)\in p\mathbb Z_p.
\]
取此式的局部指数得到 \(X_N^d\) 在 \(1+p\mathbb Z_p\) 中的 d 次根。其极限如上。

要证明这些选择相容，注意它们都在 \(\mathbb Q_p\)，而所有 d 均与 \(p-1\) 互素。有限组选择通分取公分母 D，仍与 \(p-1\) 互素。实端任意两个单项式的比若为有理数，局部端保持此比，因为其 D 次幂相同且 \(\mathbb Q_p\) 中没有非平凡 D 次单位根。不同的有理数倍数类上的正实根在有理数上又线性无关。事实上 D 为奇数，在 \(\mathbb Q(\zeta_D)\) 上加入所有这些 D 次根，所得扩张为 Galois 扩张，每个单项式是一个特征向量。若两个特征相同，其比在分圆域里，是正实有理数的 D 次根。它的所有共轭都是实数，因为分圆域的复共轭与整个群交换。奇数次只有一个实根，故比值为有理数。不同特征的向量线性无关即得断言。因此所有多项式关系均保持，得到子域嵌入，再延拓到代数闭包。

## 障碍

若 \(\gamma=q\in\mathbb Q\)，实极限在 E 值环中具有表示 \(p^{p-1}e^{(p-1)^2q}\)。对几乎所有 p，将它取 p 次幂后再按这个表示作局部指数特化，得到的赋值为 \(p(p-1)\)，而样本极限的 p 次幂赋值为零。两端的极限运算与该特化是否相容正是缺失的信息。仅凭存在统一的代数闭包嵌入不能推断这个相容性。

## 微小扰动

对固定 p，任取 \(u\in1+p\mathbb Z_p\)，令 \(h=v_p(\log_p R_2)<\infty\)，因为 \(R_2>1\) 是有理数。对充分大的 N，\(a\ge h\)。取
\[
 t_N\equiv d\,\frac{\log_p u}{(p-1)\log_p R_2}\pmod {p^{a+N}},\qquad
 |t_N|\le p^{a+N}/2.
\]
把 \(b_2\) 增加 \(t_N\)，实处指数的变化仅为 \(O_p(p^{-2N})\)，同一嵌入下局部极限却乘上了任意指定的 u。扰动因子的绝对对数 Weil 高度也是 \(O_p(p^{-2N})\)，因为它是固定正有理数的有理次幂。可先把嵌入定义在全部合乎上述条件的正根生成域上，再选择 u。这个例子只保留实权重精度，第二个权重在局部趋向 \(1/2\) 的条件被改变。

## 多处的同类现象

给每个素数 p 任意指定 \(u_p\in\mathbb Z_p^\times\)。令 \(D_N\) 为 \(N^3\) 与 \(2N^3\) 之间的素数，\(A_N=\prod_{p\le N}p^N\)。用中国剩余定理取
\[
 1\le B_N\le A_N,\quad B_N\equiv u_p^{D_N}\pmod{p^N}\quad(p\le N).
\]
则 \(Y_N=B_N^{1/D_N}\) 的正实根趋向 1，且绝对对数高度至多 \(O(1/N)\)。对每个固定 p 可同时选择一个嵌入，使 \(N\ge p\) 时
\(\iota_p(Y_N)\equiv u_p\bmod p^N\)。因 \(D_N\) 与 \(p(p-1)\) 互素，在局部单位群上取该次幂是自同构。选根相容性同上。还可和该 p 的牛顿级数嵌入同时选择。若希望 Y 本身全为代数整数，当前构造已满足。

所以仅用各处同时选根、实极限、高度趋零和各固定素数处的收敛速度，无法把局部单位值钉住。此处只要求每个素数处的一个嵌入，没有要求全部共轭同时逼近。
