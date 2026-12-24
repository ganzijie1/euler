# \(M(\gamma)\) 所需的最小绝对实现公理

下面不是已有定义，而是把 Euler 常数问题所需的统一对象写成可检验的公理包。

## 数据

取一个二维有理向量空间 \(V_{\mathbb Q}\)，并为每个好素数 \(p\) 和复端 \(\infty\) 指定

\[
V_{\infty,\mathrm{B}},\quad
V_{\infty,\mathrm{dR}},\quad
V_{p,\mathrm{rig}},
\]

以及以下结构。

1. 复端快速衰减 Betti--de Rham 比较同构 \(c_\infty\)。
2. 每个 \(p\) 处的刚性 Frobenius \(\Phi_p\) 和 Dwork 比较同构 \(c_p\)。
3. 兼容的整格 \(\Lambda_\infty,\Lambda_p\)。
4. 一个定义在 \(\mathbb Q\) 上的代数群
\[
G=\mathbb G_a\rtimes\mathbb G_m.
\]

在复端的比较矩阵要求含有
\[
P_\gamma=
\begin{pmatrix}1&\gamma\\0&2\pi i\end{pmatrix},
\]
在 \(p\)-进端的特征直线要求斜率
\[
a_p=\frac{2p}{p-1}\Gamma'_p(0).
\]

## 四条公理

\(\mathrm{A1}\) 所有 \(c_\infty,c_p\) 来自同一个有理对象的实现函子。

\(\mathrm{A2}\) Frobenius、Betti 单值作用和比较同构在张量、对偶、子对象和商对象下相容。

\(\mathrm{A3}\) 对任意定义在 \(\overline{\mathbb Q}\) 上的多项式 \(F\)，若
\[
F(P_\gamma)=0,
\]
则
\[
F(P_\gamma g)=0
\]
对 \(g\in G\) 的整个代数轨道成立。

\(\mathrm{A4}\) 轨道的 Zariski 闭包正是 \(G\) 的二维轨道，没有额外稳定子。

## 推论

若 \(\mathrm{A1}\)--\(\mathrm{A4}\) 成立，则 \(\gamma\) 与 \(2\pi i\) 代数独立。

证明只需写出
\[
P_\gamma
\begin{pmatrix}1&b\\0&a\end{pmatrix}
=
\begin{pmatrix}1&b+a\gamma\\0&a\,2\pi i\end{pmatrix}.
\]
若 \(F(\gamma,2\pi i)=0\)，由 \(\mathrm{A3}\) 得
\[
F(b+a\gamma,a\,2\pi i)=0.
\]
变量 \(b\) 使第一坐标遍历 \(\mathbb C\)，变量 \(a\ne0\) 使第二坐标遍历 \(\mathbb C^\times\)，所以 \(F\) 必为零多项式。

## 当前状态

对 \(M(\gamma)\)，Fresán--Jossen 已经给出二维指数动机、周期矩阵和群 \(G\)，因此 \(\mathrm{A4}\) 的纯代数部分已完成。Li--Zhang 的结果提供 \(p\)-进 de Rham--刚性比较，部分支持 \(\mathrm{A2}\) 的局部版本。

尚未证明的是 \(\mathrm{A1}\) 的统一全局实现和 \(\mathrm{A3}\) 的指数周期轨道不变性。它们正是当前条件性证明的核心缺口。

