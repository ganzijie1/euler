# 有理比较算子在极点格上的精确最小高度

取[指数周期笔记中的极点格](euler-mascheroni-exponential-period.md#the-finite-pole-filtration)，
\[
 N=\begin{pmatrix}0&0\\1&0\end{pmatrix},\quad
 P_c=\begin{pmatrix}-c&1\\2\pi i&0\end{pmatrix},\quad
 \Lambda_n=\frac1{n!}(I+H_nN)\mathbb Z^2,\quad H_0=0 .
\]
先取有理数 \(c=a/b>1/2\)，既约且 \(b>0\)。固定 \(M\ge2\)，记 \(L=\operatorname{lcm}(1,\ldots,M)\)，\(J=\operatorname{lcm}(L,b)\)。在 \(d\) 重张量上考虑有理算子 \(T\)，要求

* \(T\Lambda_n^{\otimes d}\subseteq\Lambda_n^{\otimes d}\)，对 \(0\le n\le M\) 成立。
* \(P_c^{\otimes d}T(P_c^{\otimes d})^{-1}\) 有理。

令 \(E(X)=(I+XN)^{\otimes d}\)，\(B(X)=E(-X)TE(X)\)，\(h=\deg B\)。则对每个 \(1\le h\le d\)，标准基中最大条目绝对值的最小可能值恰为
\[
 \boxed{(cJ)^h}.
\]
本估计对随 \(M\) 变化的次数和算子同样成立。

## 每一块的整除条件

按张量基中第二个基向量出现的次数分块。令 \(C=B(c)\)，这是有理矩阵。由 \(P_c=P_0(I-cN)\)，比较矩阵是 \(P_0^{\otimes d} C(P_0^{\otimes d})^{-1}\)。在行列置换之外，各块乘以 \(2\pi i\) 的相应整数次幂。因 \(\pi\) 超越，非零次幂均非有理数，所以 \(C\) 保持分块。反之，任意有理分块对角 \(C\) 都满足第二项条件。

故
\[
 B(X)=E(c-X)CE(X-c)=\sum_{k=0}^d(c-X)^k A_k,
\]
其中 \(A_k\) 仅把第 \(j\) 块送入第 \(j+k\) 块。不同幂次的支撑互不相交。第一项条件等价于全部 \(B(H_n)\) 整系数。取 \(n=0\)，对角块给出 \(C\) 整系数，于是每个 \(A_k\) 也整系数。对全部 \(0\le n\le M\)，\(c-H_n\) 的既约分母的最小公倍数为 \(J\)，因为初值为 \(c\)，相邻差为 \(-1/n\)。故精确条件为
\[
 J^k\mid (A_k)_{ij}\qquad\text{对每个条目成立}.
\]
取 \(k=h\)，\(T=B(0)\) 至少有一个条目绝对值不小于 \((cJ)^h\)。

## 达到下界

令
\[
 T_*=\begin{pmatrix}J/2&0\\cJ&-J/2\end{pmatrix}.
\]
因 \(J\) 为偶数且 \(b\mid J\)，这是整矩阵。用 \(I+XN\) 共轭后左下角变为 \(J(c-X)\)，故满足两项条件。取 \(T_*^{\otimes h}\otimes I^{\otimes(d-h)}\) 即达到所述下界。

## 对欧拉常数的含义

若 \(c=\gamma\) 为有理数，则 \(1/2<c<1\)，以上公式适用。它要求每个能检测 \(c\) 的有理比较算子在清除前 \(M\) 层格的分母后，标准基高度至少为 \((\gamma L)^h\)。这一结论不带随张量次数增加的损失。比较矩阵仅为实数的情形不在此证明的假设内。仍需额外论证，说明假想有理关系应产生低于这个门槛的算子。显式的 \(T_*\) 表明，仅从有理性构造的投影可恰好付出这一代价。
