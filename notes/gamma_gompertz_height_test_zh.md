# 利用最大子式约分后的高度判别欧拉常数的有理性

采用[矩形行列式](gamma_gompertz_fibres_zh.md)的记号，取 \(m=n^4\)。记
\[
 H_n(c)=\max_{|J|=n}|\det M(c)_{:,J}|/g(c),\qquad
 Z_n=\min_{\substack{0\le a\le b\le 2^{n^2}\\(a,b)=1}} H_n(a/b)/H_n(0).
\]
则
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 Z_n>2^{-3n^3}\quad\text{对无穷多个 }n\text{ 成立}.
\]
此判据只涉及有限整数运算，但未证明右侧的无穷性。

## 实处

写 \(W_j(c)=p_j-cq_j\)，把由这些数构造的同形矩阵的最大子式绝对值记作 \(D(c)\)。令 \(E_n=(m!)^n\)。我们使用
\[
 D(0)=E_n\exp(2n^3+O(n^2\log n)),\qquad
 D(\gamma)\le E_n\exp(-2n^3+O(n^2\log n)).
\]
第一式上界和第二式由 \(q_j=j!\exp(2\sqrt j+O(\log j))\) 及 \(|W_j(\gamma)|\le j!\exp(-2\sqrt j+O(\log j))\) 得出，因 \(j=m+O(n)\)，见[两组积分](gamma_gompertz_gamma_spectrum_zh.md)。

对 \(q_j\) 的前 \(n\) 列方阵，由 Gram 行列式积分公式，将各变量分别限制在 \([m+2i,m+2i+1]\)，\(0\le i<n\)，Vandermonde 平方至少为 1。由 \(I_0(2\sqrt t)\) 的级数取 \(\lfloor\sqrt t\rfloor\) 项，其权 \(t^m e^{-t-1}I_0(2\sqrt t)\) 在这些区间上一致至少为 \(m!\exp(2\sqrt m-O(\log m))\)。故该行列式至少为 \(E_n\exp(2n^3-O(n\log n))\)。

若 \(\delta=|\gamma-c|\ge e^{-2n^2}\)，把前 \(n\) 列按 \(W_j(c)=(\gamma-c)q_j+W_j(\gamma)\) 展开。为控制混合项，可用如下统一的特征值估计。对所有次数小于 \(n\) 的 \(S\)，令 \(v\) 为其系数列，\(Q_0\) 为刚才的 \(q\) 方阵。在 \([m,m+1]\) 用平移 Legendre 基，因其前 \(n\) 项幂基系数均为 \(\exp(O(n\log m))\) 以内，有
\[
 v^tQ_0v\ge m!\exp(2\sqrt m-O(n\log m))\|v\|^2 .
\]
而对应的 \(W(\gamma)\) 方阵算子范数至多 \(m!\exp(-2\sqrt m+O(n\log m))\)。因此相对 \(Q_0\) 的全部特征值绝对值为 \(o(\delta)\)，得到
\[
 D(c)\ge (\delta/2)^n E_n\exp(2n^3-O(n\log n)).
\]
特别地 \(c=0\) 给出所需下界。

## 有理候选

由公因子比较，
\[
 2^{-n}D(c)/D(0)\le H_n(c)/H_n(0)\le (2b)^nD(c)/D(0).
\]
若 \(\gamma\) 有理，取 \(c=\gamma\)，右端为 \(\exp(-4n^3+O(n^2\log n))\)，最终小于判据阈值。

若 \(\gamma\) 无理，取趋于无穷的相邻连分数收敛分母 \(q_i,q_{i+1}\)，并选最大 \(n\) 满足 \(2^{n^2}<q_{i+1}\)。对任何允许的候选，由第二类最佳逼近，
\[
 |\gamma-a/b|\ge 1/(2b q_{i+1})\ge 2^{-2n^2-O(n)}.
\]
故沿这些 \(n\)，上面的实处下界适用，\(Z_n\ge2^{-2n^3-O(n^2\log n)}>2^{-3n^3}\)。
