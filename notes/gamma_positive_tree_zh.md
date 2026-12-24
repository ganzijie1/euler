# 去修正差分的二进零点计数

采用[去修正差分](gamma_positive_difference_density_zh.md)的 \(b_n,c_n\) 与最简分母 \(B_n\)。有
\[
 \#\{2\le n\le X:v_2(c_n)> (\log_2 X)^2\}=O(\log X).
\]
因此除了 \(O(\log X)\) 项，
\[
 \log B_n\ge\lfloor n/2\rfloor\log 2-O((\log X)^2).
\]
这把[任意正幂界](gamma_positive_sparse_zh.md)中的直接候选数降至对数量级。

## 提升原有整数同余

写 \(q_k=p_k-1/(k+1)^2\)。根据[正矩公式](gamma_positive_laguerre_zh.md)，
\[
 q_k=\sum_{i=0}^k i!\binom ki^2(2H_{k-i}-H_i).
\]
故 \(q_k-2H_k Q_k\) 为以下多项式逐项求和的值
\[
 -i!H_i\binom ki^2-2\binom ki\frac{d}{dk}\big(i!\binom ki\big).
\]
每项在 \(k<i\) 的非负整数也为零。次数至多 \(2i\)。第二项中导数是 i 个连续整数去掉一个因子的乘积之和，每个乘积的赋值至少为 \(v_2(i!)-\lfloor\log_2 i\rfloor\)，按二次幂整除层计数即得。第一项同样。取 n 阶前向差分，仅 \(i\ge n/2\) 的项保留。再用[调和数差分](gamma_positive_difference_density_zh.md)及
\[
 b_j=\sum_{i=\lceil j/2\rceil}^j\frac{j!}{(j-i)!}\binom i{j-i},\qquad
 v_2(b_j)\ge v_2(j!)-v_2(\lfloor j/2\rfloor!)=\lfloor j/2\rfloor,
\]
得到
\[
 v_2\left(c_n-2(-1)^{n-1}\sum_{j<n}\frac{(-1)^j b_j}{n-j}\right)
 \ge n/2-2\log_2(n+1)-3.
\]
其中 \(2b_nH_n\) 也已吸收。

## 截断与同余类

设 \(h=\lfloor\log_2 X\rfloor+1,\ L=12h+40,\ M=12h^2+40\)。先考虑 \(n>2M\)，取
\[
 F(x)=\sum_{0\le j<L}\frac{(-1)^j b_j}{x-j}.
\]
把 L 换成 M 所得函数记为 G。两者尾项赋值分别至少 \(\lfloor L/2\rfloor-h,\lfloor M/2\rfloor-h\)。故对充分大的 h，每个所求例外都满足 \(v_2(F(n))\ge 3h,\ v_2(G(n))\ge h^2/2\)。F 在代数闭包中至多有 \(L-1\) 个有限零点，按重数计算。

对模 \(2^t\) 的每个类 a，定义 \(g_t(a)\) 为 F 在 \(x=a+2^t w\) 代入后分子系数最小赋值减去分母系数最小赋值。由 Gauss 范数的乘法性，每个根 \(\lambda\) 贡献
\(\min(t,v_2(a-\lambda))\)，极点贡献相反数，另有共同常数。于是
\[
 \sum_{a\bmod 2^t}\max(0,g_t(a)-g_{t-1}(a))\le 2(L-1).
\]
确实，每个零点只有在 \(v_2(a-\lambda)>t-1\) 时才对增量有正贡献，至多涉及一个模 \(2^{t-1}\) 类的两个子类，每次至多 1。

## 两个尺度的圆盘

取 \(s=\lfloor(\log_2 h)/2\rfloor,\ t=\lceil\log_2(M+1)\rceil\)。在任一模 \(2^s\) 的盘中，取最小非负代表 a，换元 \(x=a+2^s w\)。乘上
\[
 D(w)=\prod_{j<L}(x-j)/2^{\min(s,v_2(a-j))}
\]
其中每个分式都在乘积内。每个因子系数最小赋值为零。多项式 \(DF\) 的常数项只来自 \(j=a\)，赋值为
\[
 v_2(b_a)-s+\sum_{j<L,\ j\ne a}\max(0,v_2(a-j)-s)
 =O(\sqrt h\log h).
\]
这里用 \(b_a\le a! e^{2\sqrt a}\)（由 \(b_a\le Q_a\)）和各层倍数计数。各项的标量系数赋值至少为 \(-s\)，至多 \(1+L/2^s\) 个因子的线性系数是单位。因此最低赋值最后出现的次数至多为 \(O(\sqrt h\log h)\)。这个次数恰为闭单位盘内的零点数，按重数计算。将多项式分成一次因子，逐项归一化后约化到剩余域，只有根在盘内的因子保留一次项，便得此事实。

由此在每个较小的模 \(2^t\) 盘上，
\[
 g_t\le g_s+(t-s)O(\sqrt h\log h)=O(\sqrt h\log^2 h)=o(h),
\]
因为只有原盘内的零点能增加赋值。每个小盘内 F 的零点数也至多 \(O(\sqrt h\log h)\)。

## 从短截断转移到长截断

若小盘内 F 没有零点，则其中任何非极点整数 n 都有 \(v_2(F(n))\le g_t\)，因为只有极点能改变赋值。故只须保留含 F 零点的盘，至多 \(L-1\) 个。

在小盘上 \(G-F\) 的 Gauss 赋值至少为 \(\lfloor L/2\rfloor-t>g_t\)。乘上按同样方法归一化的全部 M 个线性因子后，两个多项式在最低赋值处的约化完全相同。因此 G 在盘内的零点数等于 F 的零点数加上新引入的极点数，后者至多 1，因为 \(2^t>M\)。G 在全部保留盘内共至多 \(2L\) 个零点，单盘内至多 \(O(\sqrt h\log h)\) 个。

若一个例外 n 与盘内每个 G 零点的距离赋值都小于 h，由因子分解有
\[
 v_2(G(n))\le g_t+h\,O(\sqrt h\log h)=o(h^2).
\]
这与例外所需条件矛盾。因此每个例外都对应一个距离赋值至少 h 的零点。两个不同整数 \(n\le X<2^h\) 不可能对应同一零点。故例外总数为 \(O(h)\)。

最后，对 \(n\le2M\) 的部分把上界 X 换成 \(2M\) 重复，阈值只会下降，且新的 h 为 \(O(\log h)\)。递归求和仍为 \(O(h)\)，得证。


