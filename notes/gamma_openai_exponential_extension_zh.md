# OpenAI 轨道机制对 Euler 常数的最短扩展

## 已有对象

Fresán--Jossen 构造了指数动机 \(M(\gamma)\)，它是二维扩张

\[
0\longrightarrow\mathbb Q(0)\longrightarrow M(\gamma)
\longrightarrow\mathbb Q(-1)\longrightarrow0.
\]

在适当的 Betti--de Rham 基下，周期矩阵可以写成

\[
P_\gamma=
\begin{pmatrix}1&\gamma\\0&2\pi i\end{pmatrix}.
\]

其动机自同构群为

\[
G=\left\{\begin{pmatrix}1&b\\0&a\end{pmatrix}:a\in\mathbb G_m,\ b\in\mathbb G_a\right\}.
\]

因此

\[
P_\gamma\begin{pmatrix}1&b\\0&a\end{pmatrix}
=\begin{pmatrix}1&b+a\gamma\\0&a\,2\pi i\end{pmatrix}.
\]

## 指数动机版轨道定理

定义命题 \(\mathrm{EPOT}\) 如下。

> 对于由指数连接的 de Rham 上同调、Betti 快速衰减上同调、相应的 \(p\)-进刚性实现以及 Tate 线通过张量、对偶、子对象和商对象构造的系统，任何周期矩阵条目之间的代数关系都在其动机自同构群的轨道上恒成立。

这个命题是 OpenAI 轨道定理的指数动机扩展。OpenAI 论文本身处理的是光滑拟射影簇、光滑相对除子、普通 Betti--de Rham 比较和相容的 Tate 系统。它没有直接给出指数连接的非正则情形或快速衰减边界的版本。

## 轨道计算

假设 \(\mathrm{EPOT}\) 成立。若存在非零
\[
F(X,Y)\in\overline{\mathbb Q}[X,Y]
\]
满足
\[
F(\gamma,2\pi i)=0,
\]
则轨道定理给出
\[
F(b+a\gamma,a\,2\pi i)=0
\]
对所有 \(a\ne0\) 和 \(b\) 成立。

固定 \(a\)，令 \(b\) 遍历 \(\mathbb C\)。第一坐标 \(b+a\gamma\) 遍历整条复直线。于是 \(F(X,a\,2\pi i)=0\) 作为 \(X\) 的多项式恒成立。再令 \(a\) 遍历 \(\mathbb C^\times\)，第二坐标也遍历 \(\mathbb C^\times\)。因此 \(F\) 必须是零多项式，矛盾。

所以

\[
\mathrm{EPOT}\Longrightarrow
\gamma\ \text{和}\ 2\pi i\ \text{代数独立}.
\]

特别地，

\[
\mathrm{EPOT}\Longrightarrow\gamma\ \text{超越}
\Longrightarrow\gamma\ \text{无理}.
\]

## 缺口的精确分解

从 OpenAI 版本到 \(\mathrm{EPOT}\) 需要补上三项。

1. 把普通相对上同调替换成指数连接的快速衰减上同调。
2. 证明 Betti、de Rham 和 \(p\)-进 Dwork 实现之间的同一算术轨道比较。
3. 证明 blow-up、边界标记和快速衰减条件下的轨道仍然由 \(\mathbb G_a\rtimes\mathbb G_m\) 给出，而没有隐藏的稳定子。

Li--Zhang 的比较定理提供了指数扭曲 de Rham 上同调与带 Dwork 晶体的刚性上同调之间的局部比较。它还没有提供第 2 项所需的复端 Betti 标记和 \(p\)-进标记的全球轨道定理。

因此，当前最短的严格结论是

\[
\boxed{\text{指数动机版 OpenAI 轨道定理}\Longrightarrow\gamma\text{ 超越}.}
\]

这比“经典 Schanuel 猜想推出 \(\gamma\) 无理”更精确。经典 Schanuel 只控制有限个 \(z_i,e^{z_i}\)，而 \(\gamma\) 的已知自然表达是指数周期和 Gamma 导数，尚未被化成这种有限指数数据。

