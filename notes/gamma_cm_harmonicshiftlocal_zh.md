# 允许按素数平移一个调和数增量

对 \(\mathcal Q=[X,2X]\cap\mathbb P\)，令 \(M=\prod_{q\in\mathcal Q}q\)。在原来的 \(Z_b(P)\) 之外允许使用整系数多项式 \(R_q=\sum_j r_{q,j}x^j\)，并记
\[
 W_b=Z_b(P)+\sum_{q\in\mathcal Q}\sum_j\frac{r_{q,j}}{bj+q}.
\]
附加项是调和数之差 \(H_{bj+q}-H_{bj+q-1}\)。这改变了原来的取值问题。下述结论不意味着 \(Z_b(P)\) 本身相等。

固定 \(\lambda>2\)。可取质量一、对数和为零的 P，以及各 \(R_q\)，全部次数为 \(X^{O_\lambda(1)}\)，无常数项，满足
\[
 \log(1+\|P\|)=O_\lambda(X/(\log X)^2),\qquad
 \sum_q\|R_q\|\le e^{-X^8}.
\]
所有 \(b\in\mathcal Q\) 都有 \(W_b=Y\)，其中
\[
 |Y-\gamma|\le e^{-\lambda X},\quad
 M\mid\operatorname{num}(Y),\qquad
 \log\operatorname{den}(Y)\le(1+\lambda+o(1))X .
\]

## 一列只调节自己的素数

取 \(H=\lceil X^{10}\rceil,\ K=\lceil X^7\rceil\)，对每个 q 选 \(J_q\in[X^{20},2X^{20}]\)，使 \(v_q(J_q+1)=13\)。取
\[
 R_q=c_q q^{15}x^{J_q}(1-x)^H .
\]
记第 q 列在 b 行的值为 \(C_{bq}\)，暂取 \(c_q=1\)。差分给出
\[
 C_{bq}=\frac{q^{15}b^H H!}{\prod_{i=0}^H(b(J_q+i)+q)}.
\]
当 \(b=q\) 时，\(v_q(C_{qq})=15-1-13=1\)，因为 \(H<q^{13}\)，其余因子提出 q 后赋值和为 \(v_q(H!)\)。当 \(b\ne q\) 为网格中的另一素数时，\(v_b(C_{bq})\ge H\)。这些事实使模 \(b^K\) 的每个坐标可以独立匹配任意 b 的倍数。所有 \(c_q\) 可取 \(0\le c_q<q^K\)。用 beta 积分即得范数界，在实数端对全部 \(b\ge X\)，平移项合计绝对值也至多 \(e^{-X^8}\)。

## 从局部调节到等式

取 D 为 \((2X,X^4]\) 内不同素数的乘积，满足 \(Me^{\lambda X}\le D\le X^4Me^{\lambda X}\)。取
\[
 Y=M\lfloor\gamma D/M+1/2\rfloor/D.
\]
先用[指数逼近](gamma_cm_harmoniccheb_zh.md)取精度 \(e^{-(\lambda+15)X}\)。在这个起点用各列将目标 \(Y-\sum_q c_q C_{bq}\) 与 \(Z_b(P)\) 的局部差调至 \(b^K\)。各目标分母中的最高素数幂为多项式大小，因为部分分式的各个分母均为多项式大小。用下述改进的实数右逆即得结论。

## 实数右逆的改进

在[实数右逆](gamma_cm_harmonicrealstep_zh.md)中将素数从小到大排列。第 i 个节点与第 j 个节点的距离至少为 \(c|i-j|/X^3\)。所以 Lagrange 分母中其余 \(n-1\) 个非零节点带来的因子至少为
\[
 (c/X^3)^{n-1}(i-1)!(n-i)!\ge(c'n/X^3)^{n-1}.
\]
到零的距离至少 \(1/(4X^2)\)，因此整体逆矩阵的上界可从 \(e^{(3+o(1))X}\) 改为 \(e^{(2+o(1))X}\)。对任意固定 \(\lambda>2\)，修正所需的范数至多 \(e^{-(\lambda-2-o(1))X}\)。取整与精确还原不变。

这里没有得到分母小于误差倒数的结论。共同值的选取直接使用了 \(\gamma\) 的位置，任意固定非零有理数也允许同样的舍入精度。
