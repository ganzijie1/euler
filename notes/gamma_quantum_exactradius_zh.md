# Bessel 型 Frobenius 下左项的精确半径

固定素数 \(p\ge5\)，记 \(v=v_p,\ v(p)=1\)，\(\pi_p^{p-1}=-p\)。沿用[完整卷积公式](gamma_quantum_twosides_zh.md)，设 \(a_p=2p\Gamma'_p(0)/(p-1)\)，其中 \(\Gamma_p\) 为 Morita 函数。令
\[
 C_n=[t^{2n}](\Phi_{p,a_p})_{21},\qquad
 w=\frac{p-2-1/(p-1)}p,\qquad n=pd+r,\quad 0\le r<p.
\]
则
\[
 v(C_n)\ge \frac{2(d+r)}{p-1}-1+w(2d+1)+\frac1{p-1}.
 \tag{1}
\]
对每个 \(h\ge1\)，若 \(2d+1=p^h\)，全部 \(r\) 取等号。因此下左项作为 \(t\) 的幂级数的收敛半径恰为
\[
 p^{(p-1)/p^2}.
\]
这是在给定基和参数下的单个矩阵项结论。证明直接从卷积出发，无需预设过收敛性。

## 离散原函数的系数

记 \(\sigma_m=\sum_{i=1}^{p-1}i^{-m}\)。沿用[半阶计算](gamma_quantum_digit_zh.md)的对数
\[
 b(X)=-2\log_p(-(p-1)!)+\sum_{m\ge1}
 \frac{2(-1)^mp^m\sigma_m}m X^m .
\]
取 \(S_m(X)\) 为 \(\sum_{i=0}^{X-1}i^m\) 的多项式延拓，\(S_0=X\)。令 \(f(X)=\sum_{m\ge0} b_m S_m(X)\)，其中 \(b_m=[X^m]b\)。用 \(B_i\) 表示 Bernoulli 数，\(B_1=-1/2\)。有
\[
 [X^j]S_m=\binom{m}{j-1} B_{m+1-j}/j,\quad 1\le j\le m+1 .
\]
此式由幂和生成函数 \((e^{Xz}-1)/(e^z-1)\) 得到。由前文的 Stirling 展开，\(B_i\) 为 \(p^{-s}\sum_{k<p^s} k^i\) 的 \(p\) 进极限，故 \(v(B_i)\ge-1\)，且 \(i<p-1\) 时 \(v(B_i)\ge0\)。因此上述求和及其导数在闭单位盘上一致收敛。

记 \(f_j=[X^j]f\)。则
\[
 v(f_p)=p-2,\quad f_p/p^{p-2}\equiv2\bmod p,\qquad
 v(f_j)>wj+1/(p-1)\quad(j\ge1,\ j\ne p).
 \tag{2}
\]
以下给出细节。\(f_1\) 由 \(b_0\) 和 \(b_m B_m\) 求和，赋值至少为 1。对 \(j\ge2\)，第 \(m\ge j-1\) 项为
\[
 \frac{2(-1)^mp^m\sigma_m}{j(j-1)}
 \binom{m-1}{j-2} B_{m+1-j}.
\]
首项使用 \(B_0=1\)，余项使用 \(v(B_i)\ge-1\)，得下界 \(j-1-v(j(j-1))\)。对 \(2\le j\le p-1\)，首项由 \(\sigma_{j-1}\equiv0\bmod p\) 再增 1，次项用 \(B_1\) 整，故下界提高到 \(j\)。对 \(j=p\)，只有首项达到 \(p-2\)，其单位由 \(\sigma_{p-1}\equiv-1\bmod p\) 得到。对 \(j=p+1\)，首项用 \(\sigma_p\equiv0\bmod p\)，次项用 \(B_1\) 整，至少为 \(p\)。当 \(j\ge p+2\)，若 \(v(j(j-1))=0\)，原下界已足够。若该赋值为 \(l\ge1\)，则 \(l=1\) 时 \(j\ge2p\)，\(l\ge2\) 时 \(j\ge p^l\)，均有 \((1-w)j>1+l+1/(p-1)\)。这证明 (2)。

## 指数化及唯一最低项

设
\[
 F_r(X)=\exp f(X)\prod_{i=1}^r(pX+i)^{-2}.
\]
由 (2) 及 Legendre 公式，对 \(j>0\) 有
\[
 v([X^j]F_r)\ge wj+1/(p-1).
 \tag{3}
\]
事实上在 \(\exp(f_m X^m)\) 中，取第 \(l>0\) 项，扣除 \(wlm\) 后的赋值至少为 \(s_p(l)/(p-1)\)，其中 \(s_p\) 表示数位和。若 \(m\ne p\)，则严格大于此值。有限乘积中逆因子正次数 \(j\) 的系数赋值至少 \(j>wj+1/(p-1)\)。故等号恰在 \(j=p^h,\ h\ge1\) 出现，唯一最低项为
\[
 (r!)^{-2} f_p^{p^{h-1}}/(p^{h-1})!.
\]

## 完整矩阵的系数

令 \(U(n)=\prod_{1\le i\le n,p\nmid i}i,\ L_n=\sum_{1\le i\le n,p\nmid i}1/i\)。由 \(f(X+1)-f(X)=b(X)\) 及 Morita 函数的定义，
\[
 f(k)=-2\log_p\Gamma_p(pk),\quad f'(0)=-2p\Gamma'_p(0)=-(p-1)a_p .
\]
第二式由 \(k=p^s\to0\) 取差商。因 \(\Gamma_p(pk)=(-1)^{pk}U(pk)\in1+p\mathbb Z_p\)，取指数并对差分求导得到
\[
 F_r(k)=U(pk+r)^{-2},\qquad
 F'_r(k)=F_r(k)(-(p-1)a_p-2pL_{pk+r}).
\]
记
\[
 \mathcal L_d(P)=\sum_{k=0}^{d}\binom dk^2
 (P'(k)-2(H_k-H_{d-k})P(k)).
\]
重节点部分分式给出 \(\mathcal L_d(X^j)=(d!)^2[z^{j-2d-1}]\prod_{k=0}^d(1-kz)^{-2}\)，负次系数为零。因而除以 \((d!)^2\) 后的第一个非零值为 1，其余为整数。对固定 \(d\)，可由一致收敛逐项作用。利用 \(pH_{pk+r}=H_k+pL_{pk+r}\)，把卷积下标换为 \(d-k\) 得
\[
 C_n=-\frac{\pi_p^{2n}U(n)^2}{p(n!)^2}\mathcal L_d(F_r).
\]
用 \(n!=U(n)p^d d!\) 化简，得
\[
 v(C_n)=\frac{2(d+r)}{p-1}-1+
 v\left(\frac{\mathcal L_d(F_r)}{(d!)^2}\right).
\]
由 (3) 得 (1)。若 \(2d+1=p^h\)，第一个非零层次唯一达到最低赋值，故等号成立。又 \(w+1/(p-1)=(p-1)/p\)，所以 \(\liminf v(C_n)/(2n)=(p-1)/p^2\)，这就给出半径。

## 对有理斜率序列的结果

取 \(d=(p^h-1)/2\)，此时 \(d\) 的每个数位为 \((p-1)/2\)，故 \(\binom{2d}d\) 为单位。卷积权和模 \(p\) 为该数，因为 \(U(pk+r)\equiv(-1)^kr!\bmod p\)。于是
\[
 v(R_{pd+r}-a_p)=2v(d!)+wp^h+1/(p-1)
 =(p-1)p^{h-1}-h .
\]
特例 \(h=1\) 恢复半阶赋值。尤其 \(h\) 增加 1 时精度严格增长，但固定 \(p\) 的实端极限仍有[伸缩修正](gamma_quantum_twosides_zh.md)。此公式并未把 \(a_p\) 与 \(-2\gamma\) 识别为同一数。

## 整个矩阵的半径和边界

在[原联络](gamma_quantum_line_zh.md)的基下写 \(\Phi=\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)\)，\(X=\pi_p^2t^2,\ Y=\pi_p^2t^{2p},\ \theta=t\,d/dt\)。水平性给出
\[
 \theta A=-2XC+2pB,\quad \theta B=-2XD+2pYA,\quad
 \theta C=-2A+2pD,\quad \theta D=-2B+2pYC.
\]
所以
\[
 B=\frac{4(X+p^2Y)C-\theta^2C}{8p},\qquad
 D=\frac{\theta B+pY\theta C}{2(p^2Y-X)},\qquad A=pD-\theta C/2.
\]
第二式的分子可除以 \(t^2\)，余下分母的零点满足 \(|t|_p=p^{1/(p-1)}\)，严格大于 \(R=p^{(p-1)/p^2}\)。于是全矩阵的公共半径恰为 \(R\)。对 \(n=p(p^h-1)/2\)，由 (1) 的等号，\(v(C_n)-2n\log_p R\) 为固定常数，故下左项在 \(|t|_p=R\) 处通项不趋零。这里 \(\log_p R\) 指实数对数以 \(p\) 为底。

对固定 \(a\ne a_p\)，由[差矩阵公式](gamma_quantum_line_zh.md)，下左项的差为非零常数乘 \(I(\pi_pt)I(\pi_pt^p)\)（此处取偶次幂记法），其半径正好为 1，单位圆周上通项不趋零。相同的恢复公式说明整个矩阵公共半径恰为 1。特别地，形式水平性允许两类半径，单由它无法排除实端斜率为非零有理数。

[独立卷积核验](verify_gamma_quantum_exactradius.py)使用较高层的有理斜率作为有限精度参照。程序比较有理数行列式，没有直接求无限精度的 Morita 导数。[实端估计](gamma_quantum_realrate_zh.md)处理同一列次数上的实误差和分母。
