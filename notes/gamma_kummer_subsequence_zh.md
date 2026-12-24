# 允许所有分支后，任意实数均能沿子序列达到指数精度

取 \(0<\alpha<\beta<1\) 且 \(2\alpha>\beta\)。对任意实数 \(c\)，存在任意大的二次幂 \(k=N\)，代数数 \(z=3u^N\ne0\)，及 \(\mathbb Q(u)\) 中比例为 \(\delta\) 的嵌入，使得
\[
 |2\log\sigma z-c|\le e^{-k^\beta},\qquad
 1+\log k+h(z)\le\delta k^\alpha .
\]
取正实轴附近的对数。还可要求 \((1+\log k+h(z))/(\delta k^\alpha)\to0\)。这个结论对 \(c=1\) 也成立。取 \(\alpha=1/2\) 时允许任意 \(1/2<\beta<1\)。

## 代数逼近

令 \(t=e^{c/2}\)。若 \(t\) 代数，固定 \(z=t\)，取指定嵌入的全部延拓即得。以下设 \(t\) 超越。

对每个充分大的整数 \(d\)，取次数至多 \(d\)、系数在 \(0,\ldots,\lfloor e^d\rfloor\) 的所有多项式。它们在 \(t\) 处的值落在长度 \(e^{O_t(d)}\) 的区间中。相邻两值的最小间距给出非零整多项式 \(P\)，满足
\[
 0<|P(t)|\le e^{-d^2/2},\qquad \log M(P)\le d+\log(d+1)
\]
其中 \(M\) 是 Mahler 测度，后一个不等式来自单位圆上的上界。

按重数列出其本原不可约因子 \(G\)，记各自代价 \(B_G=\deg G+\log M(G)\)。由可乘性，\(\sum B_G\le3d\)。整系数常数因子绝对值至少为 1，故存在因子 \(G\) 满足
\[
 -\log|G(t)|\ge dB_G/6 .
\]
以下写 \(B=B_G,\ n=\deg G\)。将根按距离递增排列，令 \(r_i=\log^+(1/|t-z_i|)\)。由首项系数绝对值至少为 1，有 \(\sum r_i\ge dB/6\)。

若 \(i<j\)，则
\[
 |z_i-z_j|\le2\max(1,|z_i|)\max(1,|z_j|)e^{-r_j}.
\]
当 \(r_j>0\) 用三角不等式，当 \(r_j=0\) 用通常界。从非零整数判别式得到
\[
 \sum_j(j-1)r_j\le {n\choose2}\log 2+(n-1)\log M(G)\le dB .
\]
所以 \(j\ge13\) 的尾和至多 \(dB/12\)，从而 \(r_1\ge dB/144\)。这一步也处理原始多项式可能有重因子的情形。

## 选择尺度

取 \(z=z_1\)，令 \(k\) 为满足 \(k^\beta\le dB/300\) 的最大二次幂。于是 \(k^\beta\asymp dB\)，故局部对数的误差满足所需界。取 \(u\) 为 \(z/3\) 的任意 \(k\) 次根，取所有固定 \(z\) 的嵌入，于是 \(\delta=1/n\)。因 \(nh(z)=\log M(G)\)，
\[
 \frac{1+\log k+h(z)}{\delta k^\alpha}
 \le\frac{B(1+\log k)}{k^\alpha}
 \ll d^{1-2\alpha/\beta}\log d\to0,
\]
这里使用 \(1\le B\le3d\)。由[多分支下界](gamma_kummer_branches_zh.md)，在超越目标情形，这个构造中固定 \(z\) 的根分支数至少为 \(k^{1-\alpha-o(1)}\)。事实上 \(z/3\) 最终模长不为 1，因为 \(t\ne3\)。

这里只得到无穷多个尺度，未要求每个 \(k\) 都成功。允许同一嵌入的所有延拓后，逐点指数逼近、相对底域的 Kummer 同余以及上述高度预算可以同时实现。它们没有给出把普通路径行与指定指数周期作精确比较的映射。
## 每个充分大的尺度

若 \(c\) 为非零实代数数，且 \(\alpha<\beta<3\alpha/2\)，则可把上面的子序列加强为所有充分大的 \(k\)，取 \(N=2^{\lceil\log_2 k\rceil}\)。

由 [Waldschmidt，Transcendence measures for exponentials and logarithms，图 1](https://doi.org/10.1017/S1446788700021431)，\(e^{c/2}\) 的超越类型至多为 3。具体地，对任意固定 \(\epsilon>0\)，因 \(\log H(G)\le n\log2+\log M(G)\)，有
\[
 dB/6\le -\log|G(t)|\ll_{c,\epsilon} B^{3+\epsilon}.
\]
可取 \(2\beta/3<\rho<\alpha\)，再取充分小的 \(\epsilon>0\)，使 \(\rho(1+1/(2+\epsilon))>\beta\)。取 \(d=\lfloor k^\rho\rfloor\)。此时
\[
 dB\gg d^{1+1/(2+\epsilon)}\gg k^\beta,\qquad
 B\log k\ll k^\rho\log k=o(k^\alpha).
\]
前式中比值趋于无穷，因此精度和高度均有余量。例如 \(\alpha=3/5,\ \beta=17/20\) 满足比较论文的指数区间，且可取 \(c=1\)。这里的结论只验证数值条件，未验证该文其余几何与算术假设。


