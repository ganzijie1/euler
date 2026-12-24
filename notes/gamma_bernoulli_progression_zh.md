# 等差数列平方根的分母障碍

令 \(n=2^b\)，固定非负整数 \(a\) 和正整数 \(c,e\)。在[正中心阶乘](gamma_bernoulli_central_zh.md)的公式中改用
\[
 P(t)=\prod_{i=0}^{n-1}\big(t+((a+ci)/e)^2\big),\qquad D=P(-n^2)\ne0.
\]
允许再乘 \(G(-n^2)=1\) 的有理多项式，要求 \(G\) 在正半轴非负、次数 \(o(n)\)、系数公分母 \(B\) 满足 \(\log B=o(n)\)。记
\[
 A=(1-b)f_n+b f_{n/2}
 -D^{-1}\int_0^\infty \frac{P(t)G(t)-D}{t+n^2}\rho(t)\,dt.
\]
则在满足上述条件的无穷序列上
\[
 n^{-1}\log\operatorname{den}(A)\longrightarrow+\infty,\qquad
 |\gamma-A|\ge e^{-O(n)}.
\]

## 整组剩余类

取足够小的固定 \(\delta>0\) 使 \((c+e)\delta<1/2,\ \delta<1/4\)。对任一固定正整数 \(k\) 为 \(c\) 的倍数，取
\[
 n/(k+\delta)<q<n/(k+\delta/2)
\]
中的素数且 \(q\nmid B\)。令 \(n=kq+r\)，则 \(\delta q/2<r<\delta q\)。前 \(kq\) 项给出 \(k\) 个完整剩余系，故
\[
 P(t)\equiv(t^m-(-1)^m)^{2k}U(t)\pmod q,\qquad
 U(t)=t^k\prod_{i=0}^{r-1}(t+((a+ci)/e)^2),\qquad m=(q-1)/2 .
\]
有 \(U(-n^2)\ne0\bmod q\)。事实上若有额外根，因各数大小只可能是 \(a+ci=er\)。当 \(c<e\) 时充分大 \(r\) 排除该式。当 \(c\ge e\) 时，\(i'=i+ekq/c\) 为整数，\(0\le i'\le n-1\)，且 \(a+ci'=en\)，违反 \(D\ne0\)。所以 \(v_q(D)=2k\)，因为所有非零线性因子绝对值均小于 \(q^2\)。

现在 \(\deg(UG)=k+r+o(n)<m\)。逐字使用[多段矩公式](gamma_bernoulli_centralblocks_zh.md)中 \(j=2k\) 的系数计算，得 \(v_q(A)=-2k-1\)。对固定有限多个 \(k\) 的区间求和，排除 \(q\mid B\) 仅损失 \(o(n)\)。于是
\[
 \liminf n^{-1}\log\operatorname{den}(A)
 \ge\sum_{\substack{k\le K\\c\mid k}}(2k+1)
 \left(\frac1{k+\delta/2}-\frac1{k+\delta}\right).
\]
令 \(K\to\infty\)，右侧发散。

在 \([n^2,2n^2]\) 上有 \(P/|D|\ge e^{-O(n)}\)，正密度也至少为 \(e^{-O(n)}\)。由[插值与导数界](gamma_bernoulli_centralfactor_zh.md)，该区间上 \(G\) 的积分至少为 \(e^{-o(n)}\)。这给出绝对误差下界。因此固定有理的起点与步长，包括半整数平移，都不能解决直接清分母的问题。
