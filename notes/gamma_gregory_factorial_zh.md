# 固定 Gregory 截断的最简分母具有完整阶乘主项

设 \(C(Y)=\sum_{b=1}^m c_b Y^{b-1}\) 为任意固定非零整数多项式。置
\[
 Q(z)=\frac{z C(1-z)}{-\log(1-z)},\qquad
 S_{n+1}=\sum_{k=1}^n [z^k]Q(z)/k .
\]
以下研究推导将[三分之一界](gamma_gregory_fixedthird_zh.md)改进为在自然密度一的 n 上
\[
 \log\operatorname{den}(S_{n+1})=(1+o(1))n\log n.
\]
证明的关键是以 n 除以 p 的最小非负余数作为局部展开的中心。

## 迹的首项

令 \(p>m\) 为足够大的奇素数，\(e=p-1,\ E(Y)=YC(Y)\)，对原始 p 次根 \(\zeta\) 记 \(\lambda=1-\zeta,\ u=-p/\lambda^e,\ \theta=\lambda u^{1/e}\)，其中开根取约化为 1 者。对 \(0\le t<e\)，有
\[
 G_t=\sum_\zeta E(\zeta)\theta^{-t}
 \equiv -\frac{(-1)^t}{t!}\sum_b c_b b^t\pmod p .
\]
事实上 \(\theta\) 遍历 \(Z^e=-p\) 的根，令 \(\zeta\mapsto\zeta^b\) 的自同构作用于它时，所得倍数是约化为 b 的 e 次单位根。于是只须计算 \(E(Y)=Y\) 的情形。记此时的和为 \(g_t\)，则
\(g_t=\theta^{-t}\sum_{b=1}^{p-1}(1-\lambda)^b\omega(b)^{-t}\)，其中 \(\omega(b)\) 为上述单位根。

展开 \((1-\lambda)^b\)。次数 \(i<t\) 的系数和模 p 为零，因为 \(\binom bi\) 是次数小于 t 的多项式。除以 \(\theta^t\) 后这些低次项仍有正赋值。次数 t 的系数和模 p 是 \(-(-1)^t/t!\)，而 \(\lambda/\theta\) 约化为 1。高次项有正赋值。由于和在 \(\mathbb Q_p\) 中，结论成立。

记 \(M_t=\sum c_b b^t\)。在任意长度 \(K\to\infty\) 的连续区间上，\(M_t\equiv0\bmod p\) 的比例随 \(p,K\to\infty\) 一致趋于零。事实上对固定长度 B，考虑任意 B 项，若有等于非零系数个数的不同零点，则底数 b 对应的广义 Vandermonde 行列式被 p 整除（先把起始幂从各列提出）。每种行列式都是非零整数，否则有只含同样项数的非零实多项式在这些不同正底数上为零，与符号变号法则矛盾。B 固定时只有有限种行列式。故每个长度 B 的区间内只有有界个零点，再令 B 增大。

## 小于平方根的素数

设 \(X/2<n\le X,\ h=\lceil\log_2 X\rceil\)，取
\(h^2\le p\le\sqrt X/h^2\)。写
\[
 n=pk+a,\quad 0\le a<p,\quad t=k\bmod e,\quad r=n\bmod e.
\]
在固定 r 与 a 的类上，t 固定。若 \(M_t\equiv0\bmod p\) 则舍去该类。因 k 取连续整数且长度远大于 e，所舍 n 的比例一致为 \(o(1)\)。

在其余类上应用[固定多项式的分盘论证](gamma_gregory_fixedthird_zh.md)，将参数改为 \(H_0=100h,\ J=eH_0\)，中心直接取 a，插值起点 b 仍选 \(b\equiv a\bmod p,\ b\equiv r\bmod e\)。在 \(j=a,w=0\) 时
\[
 f_a(0)=\sum_\zeta E(\zeta)\theta^{a-r}
       =(-p)^{\lfloor(t+a)/e\rfloor}G_t,
\]
故其赋值至多 1。清除的分母个数至多 \(100h\)，小于 p。因此 D 乘 F 所得 R 在原点的赋值至多 0，盘半径 \(p^{1/2}\) 上的 Gauss 赋值至少 \(-2-50h\)。主部以外的误差下界 \(n/(2e)-1-h\) 也足够。完全相同的截断及按根计数得每个盘内例外数 \(O(h+K/p)\)，其中 \(K\le X/(pe)+1\)。全部盘的额外例外数 \(O(p^2h+X/p)=o(X)\)。综上，除 \(o(X)\) 个 n 外
\[
 v_p(S_{n+1})\le-\lfloor n/e\rfloor+100h.
\]
这里及以下各素数上的 \(o(X)\) 都是一致的。

## 大于平方根的素数

取 \(\sqrt X h^2\le p\le X/h^2\)，仍写 \(n=pk+a\)。于是 \(1\le k<e\)。排除 \(k+a\ge e\) 的情形，对每个 p 其比例为 \(O(X/p^2+p/X)=o(1)\)。排除 \(M_k\equiv0\bmod p\) 的情形，由连续区间的结论，所占比例一致为 \(o(1)\)。

令 \(A(z)=-\log(1-z)/z\)。此时 \(n<(k+1)e\)，所以 \(p^k[z^j]Q(z)\) 在 \(j\le n\) 时均为 p 整。除以 j 求和时只有 \(j=pk\) 可能达到赋值 \(-k-1\)，因为 \(p(k-1)<ke\)。把 A 中的 \(z^e/p\) 单独取出，其余项到 n 次均为 p 整。对逆函数作几何展开，仅有 k 次取到这一项才对下式有贡献，
\[
 p^k[z^{pk}]Q(z)\equiv(-1)^k[z^k]C(1-z)A(z)^{-k-1}=\frac{M_k}{k!}\pmod p .
\]
最后的等式在留数表达中换元 \(x=-\log(1-z)\)，得到 \((-1)^k[x^k]E(e^{-x})\)。故 \(v_p(S_{n+1})=-k-1\)。

## 加总与上界

两段素数的 \(\sum(\log p)/p=\log X-O(\log h)\)。按 n 平均，各自例外素数的此和为 \(o(\log X)\)，故舍去 \(o(X)\) 个 n 后可使其为 \(o(\log X)\)（取平均比例的平方根作为阈值）。把两段下界相加，得到
\(\log\operatorname{den}(S_{n+1})\ge n\log n-o(n\log n)\)，因为小素数段每项 \(100h\) 的误差即使全部计入也只贡献 \(O(h\sqrt X)\)。

另一方面在所有素数上 \(v_p([z^j]Q)\ge -j/(p-1)\)，且 \(p>n+1\) 的素数不出现。除以下标至多增加 \(\lfloor\log_p n\rfloor\) 层，所以分母对数至多
\[
 n\sum_{p\le n+1}\log p/(p-1)+\sum_{p^i\le n}\log p=n\log n+O(n).
\]
二次幂分段即得结论。特别地，对固定消对数的非零 C，首项支配表明清分母后的余项绝对值在自然密度一集合上为 \(\exp((1+o(1))n\log n)\)。这只约束固定多项式的构造。
