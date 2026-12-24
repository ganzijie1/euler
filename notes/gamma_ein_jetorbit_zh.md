# 多阶指数积分的取值轨道

沿用[一阶取值论证](gamma_ein_value_orbit_zh.md)的条件和 \(\mathcal E\) 的记号，将每个 \(\operatorname{Ein}(\alpha_i)\) 换成一串
\[
 E_h(\alpha_i)=\sum_{n\ge1}\frac{-(-\alpha_i)^n}{n!n^h},\qquad 1\le h\le d_i.
\]
这些量和指数 \(e^{\beta_j}\) 代数独立，且
\[
 \mathcal E\cap\overline{\mathbb Q}(e^{\beta_j},E_h(\alpha_i))
 =\overline{\mathbb Q}[e^{\pm\beta_j},E_h(\alpha_i)] .
\]
这里 \(\alpha_i\) 是互异非零代数数，\(\beta_j\) 是有理线性无关的代数数，所有列表有限。

取 \(\lambda_j\) 为诸参数生成群的整数基，\(u_j=e^{\lambda_j x}\)，\(L=\log x\)。在域 \(K=\mathbb C(x,u_1,\ldots,u_r,L)\) 上引入
\[
 M_{i,h}=[z^{h-1}]e^{-zL}\left(
 \sum_{j=1}^{d_i}E_j(\alpha_i x)z^{j-1}-
 \sum_{j=1}^{d_i}\frac{L^j}{j!}z^{j-1}\right).
\]
按 \(\theta=x\,d/dx\) 求导，各项抵消，得
\[
 \theta M_{i,h}=-e^{-\alpha_i x}(-L)^{h-1}/(h-1)!.
\]
在 1 处取 L 为零，有 \(M_{i,h}(1)=E_h(\alpha_i)\)。

这些原函数在 K 上的微分 Galois 群是全部加法平移。否则有非零常系数组合属于 K。这里 L 在指数域上超越，可绕 0 延拓无限次，指数均不变。指数变量本身的独立性见前篇。对假定的组合在指数变量上作迭代形式 Laurent 展开，提取一个右端非零的指数 \(-\alpha_i\) 的系数，得到
\[
 (\theta-\alpha_i x)R=P(L),\qquad R\in\mathbb C(x,L),\quad 0\ne P\in\mathbb C[L].
\]
在 L 的无穷远处取多项式部分，负幂对多项式部分无贡献。最高幂若高于右侧，则该系数须是 \(e^{\alpha_i x}\) 的非零常数倍，矛盾。若等于右侧，则相应有理函数 r 满足 \(r'-\alpha_i r=c/x\)，\(c\ne0\)，与 0 处的极点阶矛盾。更低次数也不可能。

这里所用的域确为 Picard–Vessiot 域。例如对每个 i 取三角方程
\[
 \theta y_0=-\alpha_i x y_0,\quad\theta y_1=-y_0,\quad
 \theta y_j=y_{j-1}\ (2\le j\le d_i).
\]
第一列取 \(e^{-\alpha_i x},E_j(\alpha_i x)-L^j/j!\)，余列是下三角对数幂矩阵。并入指数和对数的一阶及二阶系统即得。指数任意缩放并固定 L 的自同构可提升，随后可任意平移各 M。因此在 1 处得到完整的复环面乘仿射空间轨道。照前篇的 Beukers 除法及互素分式论证即得结论。

## 代入带主值的两种积分

若 \(\gamma\) 是代数数，[两个积分](gamma_cm_dickmanpairmixedpv_zh.md) \(G_0,G_1\) 是上述四个 E 值在两个互异方向的独立仿射组合，故
\[
 \mathcal E\cap\overline{\mathbb Q}(e,G_0,G_1)
 =\overline{\mathbb Q}[e,e^{-1},G_0,G_1].
\]
特别地，若能独立证明 \(1/G_0\) 或 \(1/G_1\) 是 E 函数在代数点的值，便可推出 \(\gamma\) 超越。尚无这类表示。
