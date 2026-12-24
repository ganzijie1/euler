# 线性变化的两个渐近系数

令 \(x_n=\gamma+\log n-f_n\)，并在实数中取
\[
 V=\operatorname{span}_{\mathbb Q}\{1,x_2,x_3,\ldots\}.
\]
它包含每个 \(\log n=x_{2n}-x_2+f_{2n}-f_2\)，也包含 \(\gamma\)。对任一 \(\mathbb Q\) 线性映射 \(\lambda:V\to\mathbb R\)，要求 \(\lambda(1)=0\)。用[两个系统](gamma_bernoulli_twosystems_zh.md)的系数，定义 \(u_m^{(s)}\) 为
\[
 \lambda(x_{m+s})=\sum_{k=1}^m
 \left(u_k^{(s)}L_k(m+s)+c_k^{(s)}\lambda(L_k(m+s))\right),
 \qquad s=1,2 .
\]
这是逐行定义的两个实数序列，无须 \(\lambda\) 满足乘法法则。仅保留两组 \(\limsup |u_m^{(s)}|^{1/m}<3\) 的映射。

## 分类

全部保留的映射恰满足
\[
 \lambda(\log n)=C\log n,\qquad \lambda(\gamma)=g .
\]
这里 \(C,g\) 需要尊重 \(V\) 中已有的有理线性关系。事实上，\(d(n)=\lambda(\log n)\) 完全加性，两个系统的有限截断证明只用到了所写的线性等式。因此可照用[两个系统](gamma_bernoulli_twosystems_zh.md)中的增长控制和[完全加性限制](gamma_bernoulli_additive_zh.md)。反过来，对这种映射，两个三角系统右端移项后均为 \(g-C\gamma+C f_{m+s}\)。边界递推给出
\[
 u_m^{(s)} L_m(m+s)=C\log m+g+o(1).
\]
这里非对角行和为 \(O(1/m)\)，证明与[导子判据](gamma_bernoulli_derivation_zh.md)相同。因此两列只有多项式级增长。

## 无理性判据

存在一个保留的映射，使 \(u_m^{(1)}L_m(m+1)\) 减去其对数主项后的极限非零，当且仅当 \(\gamma\) 无理。对数主项的系数可先由除以 \(\log m\) 取极限得到。

如果 \(\gamma\) 有理，那么 \(g=0\)。若 \(\gamma\) 不在 \(1\) 和各素数对数的有理线性张成空间内，可以取 \(C=0,g=1\)。剩下的情形为 \(\gamma=q+\ell\)，其中 \(q\in\mathbb Q\)，\(\ell\) 为素数对数的非零有理线性组合。此时取 \(C=1,g=\ell\)。这是良定义的，因为非零有理数的指数不可能是代数数，故常数 1 与素数对数有理线性无关。

这个分类也显示缺口。若先指定 \(g\ne0\)，直接把公式延拓到 \(V\) 需要知道它尊重哪些有理关系，这一步已经包含无理性问题。
