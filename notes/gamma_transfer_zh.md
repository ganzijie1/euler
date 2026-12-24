# 从 Schanuel 的平移思路到欧拉常数

**结论仍然未决。** 本笔记中最接近原目标的结果，是用有理泰勒系数在各个素数处的同余构造出平移，并证明一组函数的代数独立性。还缺少一个能把该平移传到实数边界值的定理。

## 一、为什么选择两个尺度

令
\[
 F(z)=\operatorname{Ein}(z)=\sum_{n\ge1}
 \frac{(-1)^{n-1}z^n}{n\,n!}.
\]
对正实数 x 有 \(F(x)=\log x+\gamma+E_1(x)\)，其中
\(E_1(x)=\int_x^\infty e^{-t}dt/t\)。所以
\[
 J_q(x)=2F(x)-F(x^2)-q
 =\gamma-q+2E_1(x)-E_1(x^2).
\]
两个对数项精确抵消。对于任何有理数 q，\(J_q\) 的泰勒系数都是有理数。若 \(\gamma=q\)，则 \(J_q(x)=O(e^{-x}/x)\)。

## 二、实际构造出的算术平移

[OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)用到导子、仿射平移以及留数。这里从原点系数构造另一种导子。先考虑有理系数幂级数构成的环 \(\mathcal B\)，其中每个级数收敛于原点附近，全部系数的分母只涉及某个有限素数集合。

对任意固定的 \(j\ge0\)，观察
\[
 p^2[z^{p+j}]f\bmod p.
\]
在 \(\mathcal B[F(z),F(z^2)]\) 里，充分大的奇素数 p 给出的结果，是某个固定有理数模 p 的剩余类。只有 \(F(z)\) 的 p 次项能在这个精度留下贡献，其值由威尔逊定理给出。这就实现了 \(-\partial/\partial F(z)\)。

先分离 \(F(z)\) 后，在 \(\mathcal B[F(z^2)]\) 里改读 \(2p+j\) 次系数，可以同样分离 \(F(z^2)\)。逐次作用于假定的多项式关系，将导出它的非零系数也为零。因此这两个函数在 \(\operatorname{Frac}\mathcal B\) 上代数独立。于是可以定义
\[
 S=\frac{\partial}{\partial F(z)}
   +\frac{\partial}{\partial F(z^2)},\qquad S(J_q)=1.
\]
这也适用于任意有限组不同的 \(F(az^m)\)，其中 a 为正有理数，m 为正整数。详见[各尺度的分离证明](gamma_transfer_derivation.md#synchronization-for-arbitrary-positive-integral-powers)。

## 三、缺失的推论

需要独立证明，若 \(f\in\mathbb Q+\mathbb QF(z)+\mathbb QF(z^2)\) 在正实轴指数衰减，则 \(S(f)=0\)。这样取 \(f=J_q\) 就有矛盾。直接代入渐近式可见，这个命题恰好等价于 \(\gamma\) 无理，不能用它作未经证明的引理。

已有两项检验限制了可用的证明方法。

- 普通绕零一圈的解析延拓对两个归一化解给出相同的平移，其差中不含该留数。[仿射微分计算](gamma_affine_differentials.md)
- 若允许 \(\mathcal B\) 中任意系数，存在实数端指数衰减但 \(S(f)=1\) 的显式反例。若系数满足在无穷远处正则奇异的线性微分方程，则衰减关系又归结为常数之间的代数关系。[反例与精确适用范围](gamma_transfer_derivation.md#boundary-failure-over-the-larger-coefficient-ring)

## 四、反函数给出的另一项检验

取 \(\chi(x)=x e^{-F(x)}\)，并在零点取其反函数 \(G\)。它有正有理泰勒系数，收敛半径恰为 \(e^{-\gamma}\)。对 \(1/2\le q\le3/5\)，写
\[
 h_n(q)=[z^n]G(ze^{-qz}).
\]
则 \(n h_n(q)\) 在 \(q<\gamma\) 时趋于正无穷，在 \(q>\gamma\) 时趋于零，仅在 \(q=\gamma\) 时趋于一。[推导与分母计算](gamma_inverse_ein.md#moving-the-real-singularity-to-1)

可以把阈值移至附近的有理数，同时保留任意给定的有限前缀、正测度、各素数处的收敛半径、每段前缀的最小公分母和主要递推同余。该构造会改变非线性方程 \(zG'=G e^G\)。所以这些局部条件本身无法排除有理阈值。[对照模型及其局限](gamma_moment_deformation.md)

## 五、核验范围

[平移运算](gamma_transfer_derivation.py)核验了 378 项系数关系和 312 项混合幂次关系。[反函数检验](gamma_inverse_ein.py)覆盖至 130 阶，并测试了 2364 项复合同余。上述有限核验不代替一般证明。这里没有声称证明了 \(\gamma\) 的无理性，也没有对这些中间结果作首创性认定。
