# 一次变号与完全有理的整数检验

用[实积分公式](gamma_residue_period_zh.md)，记
\[
 P(x)=\sum_{n\ge1} c_nx^{n-1},\qquad
 S=\sum n c_n,\qquad A=\sum n c_n(H_n-1/(2n)).
\]
要求 \(c_n\) 为整数，\(S>0,\ A\in\mathbb Z,\ P(1)=0,\ \sum_{p^j\mid n}nc_n=0\) 对每个素数幂成立。把 \(P\) 表为
\[
 P(x)=\sum_{j=0}^d r_j\binom dj x^j(1-x)^{d-j},\qquad d\ge\deg P.
\]
给出两个附加条件。去掉零后，\(r_j\) 先正后负且恰有一次变号，并且 \(\sum r_j\le0\)。那么
\[
 0<A-S\gamma\le\frac{\sum |r_j|}{12(d+1)}.
 \tag{1}
\]
证明时用 \(x=t/(1+t)\) 代入并乘 \((1+t)^d\)，由 Descartes 符号法则，\(P\) 在开区间只有一个根 \(\xi\)，左正右负。又 \(B\) 严格递增且 \(0<B<1/12\)，见[积分范数证明](gamma_residue_closure_zh.md)。于是
\[
 S\gamma-A=\int_0^1 PB<B(\xi)\int_0^1P
 =B(\xi)\frac{\sum r_j}{d+1}\le0.
\]
取绝对值并用 Bernstein 基底非负即得 (1)。

## 可直接复算的多项式

用[整数格枚举](check_gamma_residue_witness.py)得到
\[
\begin{split}
 P={}&12x-152x^2+477x^3-350x^4-686x^5+1102x^6-824x^8\\
 &+439x^9+221x^{11}-551x^{13}+128x^{14}
 +412x^{17}-228x^{19}.
\end{split}
\]
这里 \(S=12,A=7,d=19\)，检验给出 \(0<7-12\gamma<0.083\)。用
\(r_j=\sum_{i\le j}c_{i+1}\binom ji/\binom di\)
即可独立核对。

## 是否可能无限逼近

在上述条件下，存在 (1) 右端趋零的序列，当且仅当 \(\gamma\) 无理。正向因有理数的整数线性组合有固定分母。下面给出反向，说明这个检验不会因为所加的符号限制而太强。反向的构造使用了无理性。

取上方收敛分数 \(a/b\)，设 \(\epsilon=a-b\gamma\in(0,1/b)\)。沿用[一次变号构造](gamma_residue_sign_zh.md)，取小的常数 \(\eta>0\)。令 \(N=2^l\) 为首个充分大的二次幂使 \(\delta=\epsilon N^2/(b l)\ge\eta\)。沿 \(b\to\infty\)，有 \(l\to\infty\)，且 \(\eta\le\delta\le4\eta\)。

在前文构造中取 \(m\) 为
\[
 \frac{b I(P_N)+2\epsilon}{I(T_i)}
 =\frac{2a-b A(P_N)}{I(T_i)}
\]
的最近整数。需精确修正的有理数为
\(u=2a-bA(P_N)-mI(T_i)=O(N^{-2})\)，最大分母素数幂为 \(O(N)\)。取前文相同的 \(R\)，使 \(P=bP_N-mT_i-R\)，则 \(I(P)=-2\epsilon,\ S=2b,\ A=2a\)。

此时 \(m/(bl)=\lambda^2(1/2+2\delta)+O(1/l)\)。前文缩放极限中的第二项乘 \(1+4\delta\)，误差仍在每个固定复圆盘上一致趋零。由于 \(\delta\le4\eta\)，取 \(\eta\) 足够小，单根、近零二阶导数为负、尾部严格为正的结论均保持。尾部正性估计中负项主系数变为 \(4\lambda^3(1+4\delta)\)，仍严格小于 1。因此 \(P\) 在开区间只有一个单根，左正右负。

同一批估计给出
\[
 |P(e^{-z/N})|e^{-z/N}\ll (bl/N)(1+z)^4e^{-z/2}\quad(z\ge0).
\]
由 \(|B(e^{-t})-1/12|\ll t^2\)，
\[
 \int_0^1|P|\ll bl/N^2=O_\eta(\epsilon),\qquad
 \int_0^1P=12I(P)+O(bl/N^4)<0.
\]
对每个固定的 \(P\)，取 \(d\) 充分大，则 Bernstein 系数仍只有一次变号。具体地，先除去两个端点的零因子 \(x^\alpha(1-x)^\beta\)。剩余多项式的系数随升阶一致逼近网格处函数值，且相邻差乘阶数一致逼近导数值，这由上述二项式比公式及 Bernstein 导数公式可见。单根附近由导数定号，其他位置由函数值定号。乘回端点因子只插入端点零值并乘正权。又 \(\sum|r_j|/(d+1)\to\int|P|\)。因此可使 (1) 的右端为 \(O_\eta(\epsilon)\)。

尚缺在不预设无理性的条件下构造一列使 (1) 上界趋零的整数解。
