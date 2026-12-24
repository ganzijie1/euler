# 用调和和权重中的模形式乘积消去额外的有理频率

固定 \(p\ge5\)，令 \(x_k=A(k,3k+2)\) 为[双端取样](gamma_toeplitz_reciprocal_zh.md)。在[平方倒数修正](gamma_toeplitz_tensorsquare_zh.md)的权重分母 \(D\) 中取出
\[
 F_k=\frac{D^2}{(p-1)^4p^{4k(k+1)}}=\prod_{i=1}^k(1-p^{-2i})^4,
 \qquad F=\lim F_k .
\]
取 \(T_k=kF_k+k^2F_k^2\)。考察完全由有理数定义的点
\[
 u_k=(T_k x_k,T_k x_k^2)\pmod{\mathbb Z^2}.
\]
若 \(\gamma\) 无理，点列在整个二维环面均匀分布。若 \(\gamma=a/q\) 既约，则其极限分布是圆周 \(t\mapsto(qt,at)\) 上的均匀测度。此结论也适用于每个固定的正整数等差子列。

## 模形式输入

令 \(z=p^{-2}\)。由 [Nesterenko 1996 年论文定理 1 及式 (2)](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf#page=2)，Ramanujan 的 \(P(z),Q(z),R(z)\) 代数独立，又
\[
 \Delta(z)=(Q(z)^3-R(z)^2)/1728=z F^6.
\]
最后的乘积式也可从 \(z\Delta'/\Delta=P(z)=1-24\sum_{n\ge1}\sigma_1(n)z^n\) 积分得到。因此 \(F\) 超越。以下仅需要 \(F\) 无理。

## 逐个频率计算

由 \(F_k-F=O_p(p^{-2k})\) 和实误差公式，可将 \(T_k\) 换成 \(kF+k^2F^2\)，将 \(x_k\) 换成 \(\gamma\)，坐标误差趋零。对非零整频率 \((h,l)\)，设 \(\beta=h\gamma+l\gamma^2\)。若 \(\beta\ne0\)，则 \(F\beta,F^2\beta\) 不能同时有理，否则其比 \(F\) 有理。故 Weyl 多项式均匀分布定理给出该频率的平均值为零。若 \(\beta=0\)，则平均值为 1。这正是上述两种分布的傅里叶系数。

因此全部未定频率都满足 \(h+l\gamma=0\)。例如两个坐标分别均匀分布已经无条件得到，任意两条线性无关的整频率至少一条均匀分布。二维联合分布仍需排除这一条可能的整数关系。

## 舍入误差的相关平均

令 \(e(u)=u-\lfloor u+1/2\rfloor\)。定义有理数
\[
 A_N=\frac1N\sum_{k=1}^N e(T_kx_k)e(T_kx_k^2).
\]
则无条件有极限，且
\[
 \lim A_N=
 \begin{cases}
 0 & \gamma\notin\mathbb Q,\\
 1/(12aq)& \gamma=a/q,\quad a,q\text{ 均奇},\\
 -1/(24aq)& \gamma=a/q,\quad a,q\text{ 一奇一偶}.
 \end{cases}
\]
不连续点在两种可能的极限测度下均为零测集。无理时用两个积分的乘积。有理时计算 \(\int_0^1 e(qt)e(at)\,dt\)，利用非零频率 \(m\) 的傅里叶系数 \(-(-1)^m/(2\pi i m)\) 及 Parseval 恒等式，得到
\[
 \frac1{2\pi^2 aq}\sum_{j=1}^\infty\frac{(-1)^{(a+q)j}}{j^2}.
\]
两个平方平均均趋于 \(1/12\)。若改用 \(e_0(u)=u-\lfloor u\rfloor-1/2\)，则有理情形的相关极限统一为 \(1/(12aq)\)。

取整个有限取样序列的平均得到的是极限判据。这里没有独立的一致收敛速率，故有限个平均值接近零并不排除大分母。

由[一千万位分母检验](gamma_ten_million_bound_zh.md)，在两种情形下均有
\[
 \left|\lim_{N\to\infty}A_N\right|<\frac16\,10^{-20\,000\,000}.
\]
这是因为有理时 \(a/q=\gamma>1/2\)。此处仅对极限取界。
