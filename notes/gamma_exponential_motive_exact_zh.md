# 文献中的欧拉–马歇罗尼动机与条件性无理性

## 这不是新定理

下面的构造和结论来自 Fresán–Jossen 的 *Exponential Motives*，第 12.8 节。这里整理它与当前路线的关系，不把论文已有结果写成新证明。

原文入口是 [Exponential Motives, Chapter 12.8](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=277)。

## 几何构造

取
\[
 X=\operatorname{Spec}\mathbb Q[x,y],
 \qquad f(x,y)=xy,
\]
以及四条直线的并
\[
 Y=V\bigl(xy(x-1)(y-1)\bigr).
\]
相应的指数相对上同调
\[
 H^2(X,Y,f)
\]
是三维的。其周期矩阵中出现
\[
 \int_{[0,1]^2}e^{-xy}\,dx\,dy=\gamma+E_1(1),
\]
\[
 \int_{[1,\infty)^2}e^{-xy}\,dx\,dy=E_1(1),
\]
所以两者相减得到 \(\gamma\)。第三个周期是 \(2\pi i\)。

为去掉边界交点带来的多余方向，论文把仿射平面在 \((1,1)\) 处吹起。设
\[
 \pi:\widetilde X\to X
\]
为该吹起，\(\widetilde Y\) 为严格变换，\(\widetilde f=f\circ\pi\)。定义
\[
 M(\gamma)=\operatorname{im}\left(
 \pi^*:H^2(X,Y,f)\longrightarrow
 H^2(\widetilde X,\widetilde Y,\widetilde f)
 \right).
\]
论文证明 \(M(\gamma)\) 是二维指数动机。

## 扩张结构和动机群

论文的 Proposition 12.8.7 给出非平凡短正合列
\[
 0\longrightarrow\mathbb Q(0)
 \longrightarrow M(\gamma)
 \longrightarrow\mathbb Q(-1)
 \longrightarrow0.
 \tag{1}
\]
因此其半单化是 \(\mathbb Q(0)\oplus\mathbb Q(-1)\)，而非平凡扩张提供一个完整的一维幂零方向。

Corollary 12.8.8 计算出动机基本群
\[
 G_{M(\gamma)}
 =\left\{
 \begin{pmatrix}1&b\\0&a\end{pmatrix}
 :a\in\mathbb G_m,\ b\in\mathbb G_a
 \right\}.
 \tag{2}
\]
所以
\[
 \dim G_{M(\gamma)}=2.
 \tag{3}
\]

## 指数周期猜想给出的结论

Fresán–Jossen 的指数周期猜想是
\[
 \operatorname{trdeg}_{\overline{\mathbb Q}}
 \overline{\mathbb Q}(\text{所有 }M\text{ 的周期})
 =\dim G_M.
 \tag{4}
\]
把 (3) 代入 (4)，再使用周期矩阵中的 \(\gamma\) 和 \(2\pi i\)，论文得到
\[
 \gamma,\ 2\pi i
 \quad\text{代数独立}.
 \tag{5}
\]
这当然推出 \(\gamma\) 无理，甚至推出 \(\gamma\) 超越。

论文还证明了更强的相对结论。对任意普通动机 \(M\)，加入 \(M(\gamma)\) 会使动机群维数至少增加一。因此指数周期猜想推出
\[
 \gamma\text{ 在普通周期域上超越}.
\]

## 与 OpenAI 式 Schanuel 路线的关系

这里的机制和 OpenAI Schanuel 预印本的形式相似，都把数值关系转成一个群维数问题，再用周期猜想把群维数转成超越次数。

但两者的输入不同。

* Schanuel 路线处理有限个 \(z_i,e^{z_i}\) 的指数图。
* 欧拉常数路线处理带不规则奇点的指数相对上同调 \(H^2(X,Y,f)\)。
* Schanuel 本身没有把 \(\gamma\) 自动纳入它的有限指数输入。
* 真正需要的是指数周期猜想 (4)，而不是仅仅接受 Schanuel 猜想。

## 当前能严格宣称的结论

已经有文献中的条件性定理
\[
 \boxed{
 \text{指数周期猜想}
 \Longrightarrow
 \gamma\text{ 与 }2\pi i\text{ 代数独立}
 \Longrightarrow
 \gamma\text{ 超越}
 }.
\]

无条件部分是动机 \(M(\gamma)\) 的几何构造、扩张结构和动机群计算。未解决部分是指数周期猜想本身。因而这条路线已经把欧拉常数无理性归约到一个明确的动机周期猜想实例，却没有给出无条件证明。
