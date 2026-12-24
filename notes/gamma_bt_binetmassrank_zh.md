# 整数输出的两组行列式与唯一例外方向

取[变质量估计](gamma_bt_binetmassdistance_zh.md)的常数 \(c\)，设 \(B=\lfloor e^{cN}\rfloor,\ \eta=e^{-(c/2)\sqrt N\log N}\)。对 \(1\le b\le B,\ p\in\mathbb Z\)，记
\[
 \mathcal S_N=\{(b,p):F_N(b,p)\le\eta\}.
\]
未实现的点约定最小值为正无穷。于是
\[
 \{|b\gamma-p|\le\eta/2\}\subset\mathcal S_N\subset\{|b\gamma-p|\le\eta\}
\]
（两个集合均限在同一质量范围内）。

## 二选一的定量版本

若 \(\mathcal S_N\) 没有行列式绝对值为 1 的两行，则存在既约 \(p/q\) 满足
\[
 1\le q<4/\eta,\qquad |q\gamma-p|\le 4/B .
\]
在此范围内既约分数唯一，且相邻两个偶数尺度的例外分数若均存在，必定相等。

证明如下。令 \(H=\lfloor B/3\rfloor\)。抽屉原理给出既约 \(p/q\)，\(1\le q\le H,\ |q\gamma-p|\le1/(H+1)\)。若 \(q\ge4/\eta\)，取 \(1\le r<q\) 使 \(rp\equiv1\bmod q\)，置 \(s=(rp-1)/q\)。则
\[
 |r\gamma-s|\le |q\gamma-p|+1/q\le\eta/2.
\]
这两行都在集合中，行列式为 \(-1\)。唯一性及相邻相等由交叉相乘得出，行列式的绝对值至多 \(32/(B_N\eta_{N+2})=o(1)\)。

反过来，若 \(q\le1/(2\eta),\ |q\gamma-p|\le1/(4B)\)，对任意 \((r,s)\in\mathcal S_N\) 有
\[
 |qs-rp|\le q\eta+B|q\gamma-p|\le3/4.
\]
这时全部点均在该直线上。由此看出两个阈值在常数因子内匹配。

## 可判定的部分与缺口

故以下三件事等价。

1. \(\gamma\) 无理。
2. 无穷多个偶数尺度出现行列式为 \(\pm1\) 的两组整数输出。
3. 无穷多个偶数尺度出现行列式非零的两组整数输出。

若第二条失败，所有充分大的偶数尺度共享同一例外分数，令 \(B\to\infty\) 即得 \(\gamma=p/q\)。若 \(\gamma\) 有理，反向估计使第三条失败。

对某个有限尺度，可以用有理区间包住 \(\gamma\)，验证两行满足内侧不等式。即便验证的尺度很多，仍须排除从某处起例外分数永久固定。现有插值直接给出了该情形下的权重，因而仅靠插值存在性无法排除它。
