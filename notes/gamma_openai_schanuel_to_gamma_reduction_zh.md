# 从 Schanuel 轨道方法到 Euler 常数的最小桥接

## 目的

这份笔记把“用 OpenAI 的 Schanuel 证明思路处理 Euler--Mascheroni 常数”压缩成一个可以逐项检查的条件命题。它不把尚未证明的桥接步骤写成定理。

## 已知的指数动机对象

Fresán--Jossen 构造了一个指数动机 (M(\gamma))。在适当的 Betti--de Rham 基底下，它有非分裂扩张

\[
0\longrightarrow \mathbf Q(0)\longrightarrow M(\gamma)
\longrightarrow \mathbf Q(-1)\longrightarrow 0,
\]

并且周期矩阵的相关部分可以写成

\[
\begin{pmatrix}
1&\gamma\\
0&2\pi i
\end{pmatrix}.
\]

其动机 Galois 群是

\[
G_{M(\gamma)}=\left\{
\begin{pmatrix}1&b\\0&a\end{pmatrix}:a\in\mathbf G_m,
b\in\mathbf G_a\right\}.
\]

这里的周期来自带有不规则连接的快速下降积分。Fresán--Jossen 的原始资料见
[Exponential motives, §12.8](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=277)。

## 一个严格的条件命题

对 (M(\gamma)) 假设以下对象级指数周期命题：

> 若 (P(X,Y)\in\mathbf Q[X,Y]) 满足
> (P(\gamma,2\pi i)=0)，则该关系来自 (G_{M(\gamma)}) 的不变量。

则 (\gamma) 与 (2\pi i) 代数独立，因而 (\gamma) 超越，特别地 (\gamma) 无理。

### 证明

上三角群的两个标准坐标分别是加法方向 (b) 和乘法方向 (a)。群作用在扩张的周期坐标上时，

\[
(\gamma,2\pi i)\longmapsto (a\gamma+b,\ a(2\pi i))
\]

的轨道维数为 (2)。因此其坐标环中没有非零的多项式不变量。对象级指数周期命题把任何有理系数代数关系识别为群不变量，于是不存在非零的
(P\)。这正是 (\gamma,2\pi i) 代数独立的定义。\(\square\)

注意，这个条件命题只需要 (M(\gamma)) 的对象级比较定理，不需要先证明所有指数周期的统一版本。

## OpenAI Schanuel 证明还缺什么

OpenAI 的 Schanuel 预印本的核心对象是有限个 (z_j) 以及代数端点

\[
z_j=\int_1^{e^{z_j}}\frac{du}{u}.
\]

它使用 Kummer 覆盖、普通相对上同调、路径平移和固定线检验。相关预印本见
[OpenAI, Schanuel's conjecture](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)。

而 (M(\gamma)) 需要同时处理

\[
\exp(-xy),\qquad d-d(xy)\wedge,
\]

边界上的不规则奇点，以及快速下降链。普通相对上同调的固定线检验没有给出这类不规则连接的比较同构。因此，下面的蕴含目前没有证明：

\[
\text{Schanuel}
\Longrightarrow
\text{对象级指数周期命题（对 }M(\gamma)\text{）}.
\]

这不是一个技术性小步骤，而是从普通 Kummer 体系进入不规则指数上同调的范畴扩张。

## 有限逼近不能绕过桥接

令

\[
a_n=\log n-H_n.
\]

则 (a_n\to-\gamma)，且

\[
e^{a_n}=n e^{-H_n}.
\]

对每个固定的有限集合 (n_1,\ldots,n_m)，取 (H_{n_j}) 的公共分母 (D)，便有

\[
e^{a_{n_j}}=n_j t^{k_j},\qquad t=e^{-1/D}.
\]

因此有限集合只产生一个由 (t) 控制的有限 Schanuel 问题。令 (n\to\infty) 不会自动把极限 ( -\gamma) 加入任何有限生成的指数场。要从这些逼近得到无理性，至少还需要一个带有高度、误差和极限相容性的强化定理。

## 可执行的最小研究目标

要真正沿 OpenAI 路线推进，最小的下一步应当是证明下列三件事中的第一件，并检查它是否能导出第二件：

1. 为 (d-d(xy)\wedge) 构造与复快速下降同调相容的 (p)-进 Fourier 或 rapid-decay 实现。
2. 在该实现上证明路径平移的算术轨道在上三角群中 Zariski 稠密。
3. 证明比较同构把轨道中的第二坐标送到 (\gamma)，而三角链的局部项不抵消方形链的扩张坐标。

在第 1--3 步完成以前，最强可诚实陈述是上面的条件命题，而不是 Euler 常数无理性的无条件证明。

## 结论

目前已得到一个严格的归约：

\[
\boxed{
\text{对 }M(\gamma)\text{ 的对象级指数周期命题}
\Longrightarrow
\gamma\text{ 超越}
}
\]

OpenAI 的 Schanuel 轨道论证可以为这条归约提供方法论模板，但现有证明文本尚未覆盖 (M(\gamma)) 所需的不规则快速下降比较。因此，把 Schanuel 本身直接写成 Euler 常数无理性的证明仍然是不成立的。
