# OpenAI 周期轨道定理与欧拉动机的适用范围

## 核查结论

OpenAI 的 *Monodromy and algebraic relations among periods* 预印本研究的是光滑拟射影簇、光滑除子上的普通上同调，以及由直和、张量、子商和 Tate 线得到的系统。它的周期矩阵属于通常的 Betti–de Rham 比较框架。

Fresán–Jossen 的欧拉动机 \(M(\gamma)\) 属于指数动机范畴。它来自
\[
 H^2(X,Y,f),
 \qquad X=\mathbb A^2,
 \qquad f=xy,
\]
其 de Rham 实现是带连接 \(d-df\) 的不规则系统，Betti 实现是快速下降上同调。这里的周期配对是
\[
 \int_\sigma e^{-f}\omega,
\]
不是普通光滑簇的代数微分形式积分。

此外，欧拉动机中的 \(Y=V(xy(x-1)(y-1))\) 是四条直线的并，在交点处不是光滑除子。Fresán–Jossen 通过相对指数上同调和吹起处理这些交点。即使把交叉除子先分解或吹起，指数连接与快速下降结构仍然需要额外的比较定理。

## 为什么不能直接套用

OpenAI 周期轨道定理的对象范围没有包含以下两个结构。

1. 无穷远处的不规则奇点和指数连接 \(d-df\)。
2. 快速下降链群 \(H^{\mathrm{rd}}_*(X,Y,f)\) 及其与扭曲 de Rham 上同调的比较。

这里须区分维数。按 [Fresán–Jossen §12.8，定义 12.8.2](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=278)，吹起前后的两个上同调对象都是三维的，拉回的像 \(M(\gamma)\) 是二维的。下面的三阶矩阵涉及[环境对象的周期配对](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=282)
\[
\begin{pmatrix}
1&0&\gamma\\
0&e^{-1}&E_1(1)\\
0&0&2\pi i
\end{pmatrix}
\]
其中 \(M(\gamma)\) 的轨道计算应单独使用[二维扩张的周期矩阵](gamma_openai_exponential_extension_zh.md)。该矩阵上的代数独立结论依赖指数周期猜想，参见[原文第 283 页](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=283)。

## 真正需要的扩展

若要沿 OpenAI 的轨道方法处理 \(\gamma\)，至少要证明一个指数版本。

* 把普通比较空间换成快速下降比较空间。
* 把 \(2\)-进单值群作用扩展到指数连接的有限斜率局部系统。
* 证明代数关系在该指数周期矩阵的群轨道上保持。
* 对 \(M(\gamma)\) 证明轨道的 Zariski 维数等于 \(2\)。

最后一项正是 Fresán–Jossen 的指数周期猜想在这个对象上的具体实例。普通 Schanuel 即使成立，也没有自动提供前三项。

## 可复用的判断

OpenAI 的方法可以作为指数版本的模板。它目前给出的是
\[
\text{普通周期的轨道维数}
\Longrightarrow
\text{普通周期的超越次数下界}.
\]
欧拉常数需要的是
\[
\text{指数周期的轨道维数}
\Longrightarrow
\text{指数周期的超越次数下界}.
\]
这两个箭头的形式相同，定义域和局部分析不同。把前者直接当成后者使用会漏掉不规则奇点这一项。

## 最小的可迁移命题

对 \(M(\gamma)\) 只需要一个很窄的指数版本。假设存在一个指数周期矩阵的代数轨道 \(T_\gamma\)，满足
\[
 \dim T_\gamma=\dim G_{M(\gamma)}=2,
 \tag{E1}
\]
并且每个定义在 \(\overline{\mathbb Q}\) 上的多项式关系在整个轨道上保持。若 \(F(\gamma,2\pi i)=0\)，则 \(F\) 在 \(T_\gamma\) 上恒零，因而周期矩阵的 Zariski 闭包维数至多为一。这与 (E1) 矛盾。

所以只要把 OpenAI 的“关系沿轨道保持”定理扩展到这个单独的指数动机，就能得到 \(\gamma\) 与 \(2\pi i\) 的代数独立。这个窄版本比完整的指数周期猜想弱，但目前也没有证明。

## 坐标级别的轨道计算

对二维商 \(M(\gamma)\)，可取周期矩阵
\[
 P_\gamma=\begin{pmatrix}1&\gamma\\0&2\pi i\end{pmatrix}.
\]
右乘
\[
 g(a,b)=\begin{pmatrix}1&b\\0&a\end{pmatrix}
 \in G_{M(\gamma)}
\]
后得到
\[
 P_\gamma g(a,b)
 =\begin{pmatrix}1&b+a\gamma\\0&a\,2\pi i\end{pmatrix}.
\]
因此轨道坐标是
\[
 (u,v)=(b+a\gamma,\ a2\pi i),
 \qquad a\ne0,\ b\in\mathbb C.
\]
若多项式 \(F\in\overline{\mathbb Q}[U,V]\) 满足
\(F(\gamma,2\pi i)=0\)，而关系沿整个轨道保持，则
\[
 F(b+a\gamma,a2\pi i)=0
\]
对所有 \(a\ne0,b\) 成立。固定 \(a\)，变量 \(b\) 使第一坐标遍历 \(\mathbb C\)，所以 \(F(U,a2\pi i)\) 是零多项式。再让 \(a\) 变化，得到 \(F=0\)。

这就是二维代数独立性的完整形式化归约。唯一缺失的是把普通周期轨道保持定理扩展到这个指数动机。
