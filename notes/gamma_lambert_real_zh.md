# 实端的有限傅里叶系数

固定 \(p\ge5\)，令 \(N=p^h,\ h\to\infty\)。对[有限傅里叶反演](gamma_lambert_fourier_zh.md)中的非空纤维 \(S_j\) 取实端数据，仍以 \(b_{j,\infty}\) 记归一化的第二系数。则
\[
 d_j=b_{j,\infty}+j/N=
 \frac1N\left(\log N+\frac{\log p}{p-1}
 +\frac1{p-1}\sum_{a\in S_j}\psi(a/N)\right).
\]
这里取局部对数来确定有限阶特征的标号，函数值和导数在复端计算。公式来自对 \(\alpha=\beta=1\) 的[扭曲](gamma_lambert_torsion_zh.md)求导，使用分母 \(1-p^{z-1}\) 的倒数时产生 \(\log p/(p-1)\)。

对所有 \(p\mid j,\ 0\le j<N\) 求和，有
\[
 \sum_j d_j=-\gamma/p,\qquad
 \sum_j |d_j|\sim(2/p)\log N,\qquad
 \lim_{h\to\infty}\sum_j|d_j|^u=\frac{(1-p^{-u})\zeta(u)}{(p-1)^u}\quad(u>1).
\]
此外 \(b_{j,\infty}\) 在各非空纤维上的经验分布趋于 \([-1,0]\) 上的均匀分布。

## 证明

第一式从平凡特征的导数等于 \(-\gamma\) 得到。由 \(\psi(x)=-1/x+O(1)\) 在 \(0<x\le1\) 上一致成立，
\[
 d_j=\frac{\log N}{N}-w_j+O_p(1/N),\qquad
 w_j=\frac1{p-1}\sum_{a\in S_j}\frac1a.
\]
全部 \(w_j\) 之和为 \((\log N)/p+O_p(1)\)。两组非负项的重叠量 \(\sum_j\min((\log N)/N,w_j)\) 为 \(O_p(1+\log\log N)\)，因为含有 \(a\le N/\log N\) 的组至多 \(N/\log N\) 个，其余取调和和的尾部上界。这证明绝对值和与分布结论。

对 \(u>1\)，对数项与余项的 \(\ell^u\) 范数都趋零。固定 \(M\)，所有不超过 \(M\) 的正整数单位最终落在互异的纤维，因为不同正有理单位的局部对数不同。截断后求 \(u\) 次幂和，得到 \((p-1)^{-u}\sum_{a\le M,\ p\nmid a}a^{-u}\)。余下部分的 \(u\) 次幂和由凸性至多为 \((p-1)^{-1}\sum_{a>M}a^{-u}\)。令 \(M\to\infty\) 即得结论。

所以在实端，取固定有界实数替换共同常数只使每个 \(d_j\) 改变 \(O(1/N)\)。在局部端相同尺度的有理平移可能带来恰为 \(p^h\) 的放大。
