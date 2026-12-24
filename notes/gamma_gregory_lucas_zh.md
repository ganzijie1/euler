# 显式端点逼近在全部大下标的分母障碍

对[显式逼近](gamma_gregory_explicit_zh.md)中的 \(A_n\)，有
\[
 1\le\liminf_{n\to\infty}
 \frac{\log\operatorname{den}A_n}{n\log n}
 \le\limsup_{n\to\infty}
 \frac{\log\operatorname{den}A_n}{n\log n}\le2.
\]
所以无法通过挑选下标使该分母与 \(1/(n^2\log^2 n)\) 的误差相乘趋于零。

## 第一部分，精确局部公式

设 \(n=kp+r,\ k\ge1,\ 0<r<p,\ 2n<(2k+1)(p-1)\)。对 \(p\ge5\) 有
\[
 p^{2k+1}A_n\equiv
 -\frac{\binom{2k}k^2}{2k(2k)!}\pmod p.
\]
右边非零，因为 \(2r+2k+1<p\)。事实上
\[
 nQ_n=x\sum_{j=0}^{n-1}(-1)^{n-1-j}
 \binom{n-1}j\binom{n+j}j x^j .
\]
对 \(j=bp+t\) 应用 Lucas 公式，\(t>r-1\) 时第一项为零，剩余 \(r+t<p\)。从而模 \(p\) 有
\[
 nQ_n(x)\equiv rQ_r(x)P_k(2x^p-1).
\]
在 \(1\le l\le2n\) 范围内，\(H_l=G_l/l\) 的分母指数至多 \(2k+1\)，且只有 \(l=2kp\) 可能达到。对其余 \(p\) 倍数 \(up\)，\(\lfloor up/(p-1)\rfloor=u\le2k-1\)。由[整倍数计算](gamma_gregory_hankel_zh.md)中相同的反演，\(p^{2k+1}H_{2kp}\equiv-1/(2k(2k)!)\)。因为 \(2r<p\)，在 \(Q_n^2\) 的次数至少 \(2kp\) 的部分，仅有 \(P_k^2\) 的最高项能贡献，其系数和模 \(p\) 为 \(\binom{2k}k^2\)。这就给出结论。[精确分数检查](check_gamma_gregory_explicit.py)核对了 1600 个实例。

## 第二部分，倒数相位的素数平均

固定 \(0<\epsilon<1/4\)，令
\(n^{1/2+\epsilon}\le X\le n^{1-\epsilon}\)。在任何 \(X< p\le Y\le2X\) 中，固定非零整数 \(h\)，有
\[
 \sum_{X<p\le Y}(\log p)e^{2\pi i h n/p}=o_\epsilon(X)
\]
（隐含依赖 \(h\)）。以下给出所需推导。

令 \(F=|h|n/X\)，故 \(X^{c_\epsilon}\le F\le X^{1-c_\epsilon}\) 对某个 \(c_\epsilon>0\) 成立。以 von Mangoldt 函数替代素数权，素数幂误差 \(O(\sqrt X\log^2 X)\)。设 \(U=X^{1/6}\)，下标 \(s,l\) 分别表示截断于 \(\le U\) 和 \(>U\)。由 Dirichlet 卷积恒等式
\[
 \Lambda=\mu_s*\log+\Lambda_s-\mu_s*\Lambda_s*1+\mu_l*(\Lambda_l*1)
\]
分成两类求和，此处 \(1\) 是恒为 1 的函数。第一类为 \(de\) 落在目标区间内，\(d\le U^2\)，对 \(e\) 无权或有对数权，外系数至多 \(O(\log X)\)。内层区间尺度 \(E=X/d\)，相位二阶导数大小 \(\asymp F/E^2\)。由 van der Corput 二阶导数估计与分部求和，内层模至多
\[
 O\big((\sqrt F+E/\sqrt F)\log X\big).
\]
因 \(E\ge X^{2/3}\)，求和后为 \(o(X)\)。

第二类按二进区间分块，两变量尺度记为 \(D\le E\)，有 \(DE\asymp X\)，\(D\gg U\)。两边系数至多 \(O(\log X)\)。沿较长的 \(e\) 变量用 Cauchy–Schwarz 去掉系数再展开平方。对 \(d_1,d_2\) 差的绝对值为 \(j>0\)，内层的相位二阶导数大小 \(\asymp Fj/(DE^2)\)，两个乘积区间相交仍为区间。二阶导数估计后，对 \(1\le j\ll D\) 求和，可得块和 \(S\) 满足
\[
 \frac{|S|^2}{(DE)^2}\ll (\log X)^4
 \left(\frac1D+\frac{\sqrt F}{E}+\frac1{\sqrt F}\right).
\]
右侧有固定幂节省，足以吸收分块数。这证明平均公式。

## 第三部分，分母求和

对固定 \(0<\eta<1/4\)，取 \(\eta<\{n/p\}<1/2-\eta\)。在上述范围对充分大 \(n\)，这些素数都满足第一部分的严格不等式，因 \(n/p^2=o(1)\)。由第二部分及三角多项式上下逼近区间示性函数，在每个二进区间内这批素数的 \(\log p\) 加权比例趋向 \(1/2-2\eta\)，误差按 \(X\) 归一后一致趋于零。用分部求和引入 \(1/p\)，并用素数定理，得到
\[
 \sum_{\text{上述素数}}\frac{\log p}{p}
 =\big((1/2-2\eta)(1/2-2\epsilon)+o(1)\big)\log n .
\]
每个入选的素数贡献 \((2k+1)\log p\ge 2n(\log p)/p\)。先对 \(n\) 取下极限，再令 \(\epsilon,\eta\) 趋零，得到开头的下界。

## 第四部分，线性组合和二次型

第一部分右边只依赖于 \(k\)。所以 \(A_{n+1}-A_n\) 在满足同一严格区间条件的素数处至少省去一个分母因子 \(p\)，但相加系数和为 1 时该因子必保留。更具体地，取任意有理数权重 \(c_{n,j}\)，满足
\[
 \sum_j c_{n,j}=1,\qquad |j|\le n^{\beta+o(1)},\qquad \log B_n\le n^{\xi+o(1)},
\]
其中 \(B_n\) 是这些权重的正公共分母，\(\beta,\xi<1\)。则
\[
 \liminf\frac{\log\operatorname{den}(\sum_j c_{n,j}A_{n+j})}{n\log n}
 \ge 1-\max(1/2,\beta,\xi).
\]
事实上把素数区间的下限改为 \(n^{\max(1/2,\beta,\xi)+\epsilon}\)。入选素数有 \(j=o(p)\)，每个下标的商相同且余数仍符合局部估计。删去整除 \(B_n\) 的素数只损失 \(O(n^{1-\epsilon+o(1)})\) 的对数贡献。对余下素数用归一化权重求和，第三部分证明适用。

同样的结论对混合项 \(\sum_l[x^l]Q_{n+i}Q_{n+j}s_l\) 的加权和也成立。这是因为两因子的最高 Lucas 块仍有相同的首项系数和，且两余数之和小于 \(p-(2k+1)\)。因此可以先线性组合端点多项式再平方，结论仍然适用。

## 第五部分，上半段余数的修正

单个 \(A_n\) 的下极限可在前面下半段贡献的 \(1/2\) 基础上提升至 **1**。若 \(2r>p+2k+1,\ 2n<(2k+2)(p-1)\)，则有
\[
 p^{2k+1} A_n\equiv\frac{\binom{2k}k^2}{(2k)!}
 \left(-\frac1{2k}+\frac1{(2k+1)r^3}\right)\pmod p.
\]
此时 \(rQ_r\) 的次数模 \(p\) 至多 \(p-r\)，因 \(\binom{r+j}j\) 在 \(j\ge p-r,\ j<r\) 时被 \(p\) 整除。令 \(c_i=[x^i]Q_n\)。在 \(Q_n^2\) 的次数至少为 \((2k+1)p\) 的部分，每个乘积至少有一个因子被 \(p\) 整除，且要不被 \(p^2\) 整除，另一因子次数至多 \(kp+p-r\)。由于 \(Q_n\) 总次数 \(kp+r\)，唯一可能是这两个次数正好配对。

写 \(C=\binom{2k}k\)。由 Lucas 公式与阶乘中整倍数的剥离，
\[
 c_{kp+p-r}\equiv \frac{C(-1)^{r-1}}r\binom{r-1}{p-r-1},\qquad
 c_{n}/p\equiv -\frac{(2k+1)C}{r}\frac{(2r-p-1)!}{(r-1)!r!}.
\]
所以 \(2c_{kp+p-r}c_n/p\equiv-(2k+1)C^2/r^3\)，使用了 \((p-r-1)!r!\equiv(-1)^{r+1}\)。

在下标 \((2k+1)p\) 以下的 \(H_j\) 中，除 \(2kp\) 外，可能有 \(2k+1\) 阶分母的项满足 \(j\ge(2k+1)(p-1)\)。但 \(2kp+2(p-r)<(2k+1)(p-1)\)，故这些项在 \(Q_n^2\) 中对应的尾系数和均为 \(p\) 的倍数。在更高下标中只有 \((2k+1)p\) 能达到 \(2k+2\) 阶分母。将这两项用整倍数公式代入就得到修正式。[补充检查](check_gamma_gregory_explicit.py)覆盖上半段 758 例。

在前面素数平均范围内，取 \(1/2+\eta<\{n/p\}<1-\eta\)。若修正后右端为零，则 \(p\mid (2k+1)n^3-2k\)。固定 \(k\) 时这些例外素数的对数和为 \(O(\log n)\)。由 \(k\le n^{1/2-\epsilon}\)，其全部损失至多 \(O(n^{1-2\epsilon}\log n)\)。两半相加，得到所述增强。
