# 约去公共因子后保留调和和的代价

取
\[
 R_n(z)=\prod_{j=0}^{n-1}\frac{3j+1+z}{3j+2-z},\qquad
 R_n(0)=a/b,\quad (a,b)=1,\quad a,b>0 .
\]
其对数导数 \(R_n'(0)/R_n(0)=D(n)\) 正是[两端插值](gamma_quantum_bessel_newton_zh.md)中带有 \(\gamma\) 的量。记 \(c=\pi/(2\sqrt3)\)。则
\[
 \log a\sim\log b\sim cn,\qquad
 \log\operatorname{den}(abD(n))=(3-2c)n+o(n).
\]
若要求整数 \(A,B,C,E\) 满足
\[
 B\ne0,\quad \frac{A+Cz}{B+Ez}=R_n(z)+O(z^2),
\]
则 \(\max(|A|,|B|,|C|,|E|)\) 的最小值 \(M_n\) 满足
\[
 \log M_n=(3-c)n+o(n).
\]

## 素因子的分布

沿用[两个交错余数](gamma_quantum_bessel_newton_height_zh.md)的计算，对每个大于 \(\sqrt{3n}\) 的素数，两组乘积中的赋值差至多 1，且绝对值为 1 的区间恰为
\[
 1/3+O(1/p)<\{n/p\}<2/3+O(1/p).
\]
小素数逐次看各素数幂，计数差也至多为 1，因此贡献 \(O(\sqrt n\log n)\)。按前文求和得 \(\log(ab)=(\pi/\sqrt3)n+o(n)\)。又 \(\log(a/b)=O(\log n)\)，逐因子取对数即可。

对于 \(D(n)\) 的分母，取固定 \(\epsilon>0\)，考察 \(\epsilon n<p<3n\)。当 \(n\) 充分大，
\[
 pD(n)\equiv \sum_{1\le j<3n/p,\ 3\nmid j}1/j\pmod p .
\]
右侧属于仅依赖 \(\epsilon\) 的有限组非零有理数，所以赋值恰为零。这里 \(p\ne3\)。因此 \(\log\operatorname{den}D(n)=3n+o(n)\)。乘上 \(ab\) 会消去前述区间的所有大素数，其余小于 \(\epsilon n\) 的素数对两边贡献至多 \(O(\epsilon n)+o(n)\)，令 \(\epsilon\downarrow0\) 得第二式。

## 最小整数表示

写 \(A=ma,\ B=mb\)，则 \(bC-aE=mabD(n)\)。令 \(L=\operatorname{den}(abD(n))\)，必须 \(L\mid m\)，故 \(M_n\ge L\max(a,b)\)。反过来取 \(m=L\)，用互素性求解 \(bC\equiv LabD(n)\pmod a\)，并使 \(|C|\le a\)。于是 \(|E|\le b+LbD(n)\)。利用 \(D(n)=O(\log n)\) 得上界。

仅保留分式值时，对数高度主项从两个乘积的共同高度中降到 \(cn\)。加入决定调和和的一阶信息后，主项成为 \((3-c)n\)，其常数约为 \(2.0931\)，超过前文单个牛顿系数的三进贡献常数 \(1.6479\)。这个比较限于所列两种归一化。

## 放开分式值后的最佳代价

若只指定对数导数 \(D(n)\)，允许分式的常数项任意非零，则最小对数高度变成 \((3/2)n+o(n)\)。记 \(D(n)=u/v\) 最简。任一表示都有
\[
 D(n)=\frac{BC-AE}{AB},\qquad v\mid AB ,
\]
故高度至少为 \(\sqrt v\)。将 \(v\) 的各个完整素数幂依次分给当前较小的乘积，从 1 和 1 开始，最后得到互素 \(A,B\)，乘积为 \(v\)，比值在 \(1/(3n)\) 与 \(3n\) 之间，因为单个素数幂至多为 \(3n\)。解 \(BC-AE=u\)，取 \(|C|\le A\)，则 \(|E|\le B(1+D(n))\)，达到下界的指数主项。

这个优化只减少了矩阵条目的大小。恢复对数导数要计算 \(BC-AE\) 与 \(AB\)，后者的对数至少仍为 \(3n+o(n)\)。对任意个分式做一阶乘法时，各对数导数相加，这个整性限制仍适用于最终输出的矩阵。
