# 相容整数矩的截断分母

给定整数序列 \(M_j,\ j\ge1\)，要求每个前缀都能写成有限个整数节点上的整权幂矩，权重与支撑可随前缀变化。等价地，有整系数形式级数 \(A(T)\) 使
\[
 \sum_{j\ge1}M_j z^j/j!=A(e^z-1)-A(0).
\]
等价性由二项式矩的有限差分反演得到。即使要求正整数节点，\(1,\dots,L+1\) 上的二项式矩阵也为幺模。设序列不恒零，令
\[
 x_L=\sum_{j=1}^L (-1)^{j-1}\frac{M_j}{j\,j!},\qquad B_L=\operatorname{den}(x_L).
\]
则 \(\log B_L/L\to\infty\)。若这些截断值有界，则有常数 \(c>0\) 使 \(\log B_L\ge cL\log L\) 对充分大 \(L\) 成立。

## 整除投影

固定 \(r\) 使 \(M_r\ne0\)，取素数 \(q\nmid M_r\)。由 Fermat 同余，对 \(m\equiv r\bmod(q-1),\ m\ge1\)，都有 \(q\nmid M_m\)。现在对任意素数 \(p>\sqrt L\) 令 \(m=\lfloor L/p\rfloor\ge1\)。若 \(p\nmid M_m\)，则 \(p\nmid M_{mp}\)。第 \(mp\) 项赋值为 \(-m-1\)，其余项赋值至少 \(-m\)，故
\[
 v_p(B_L)=m+1 .
\]
只取上述等差数列中的有限多个 \(m\)，每个对应素数区间 \((L/(m+1),L/m]\)。由素数定理，每个固定 \(m\) 给出 \((1/m+o(1))L\) 的对数贡献。沿等差数列调和级数发散，得到第一个断言。
## 有界截断时的定量下界

若 \(x_j\) 有界，由相邻项相减知 \(\log |M_j|\le O(j\log(j+1))\) 对 \(M_j\ne0\) 成立。固定 \(0<\eta<\theta<1/3\)，在 \(L^{1-\theta}<p\le L^{1-\eta}\) 中取 \(m=\lfloor L/p\rfloor\equiv r\bmod(q-1)\)。由[倒数素数和的估计](gamma_fourier_difference.md)对 \(L/((q-1)p)\) 用等分布，所得素数的权重 \(\sum (\log p)/p\) 为
\[
 ((\theta-\eta)/(q-1)+o(1))\log L.
\]
其中 \(q=2\) 仅需素数定理。原倒数估计的常数因子从 \(1/2\) 换成固定正数，不改变任何导数的量级。每个保留素数至少贡献 \(L\log p/p\)，除非 \(p\mid M_m\)。这些例外损失至多
\[
 \sum_{1\le m\le L^\theta,\ M_m\ne0}(m+1)\log |M_m|=O(L^{3\theta}\log L).
\]
故 \(\liminf\log B_L/(L\log L)\ge1/(3(q-1))\)。若可用多个固定同余类，合并成周期集合可把 \(1/(q-1)\) 换成其密度。

