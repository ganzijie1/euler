# Gross--Koblitz 层面的 (p)-进 Mellin 候选

## 有限域 Fourier 系数

设 (p) 为奇素数，(omega) 是 (mathbf F_p^{\times}) 的 Teichmüller 特征，(pi^{p-1}=-p)，并取与 Dwork 指数相容的根。对 (0\leq a\leq p-2)，Gross--Koblitz 公式给出

\[
\tau_p(\bar\omega^{-a})
=-\pi^a\Gamma_p\left(\frac{a}{p-1}\right).
\]

这里 (	au_p) 是有限域加法特征与乘法特征的 Gauss 和。一般 (q=p^f) 时，右边变成一组 Frobenius 共轭的 (Gamma_p) 值的乘积。原始论文是
[Gross--Koblitz, Annals of Mathematics 109 (1979)](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/gross_koblitz.pdf#page=2)。

这说明 Dwork 指数的有限域 Fourier 系数确实已经包含 (p)-进 (Gamma) 数据，而不是只包含一个形式的非对角矩阵元。

## 对 Euler 扩张的候选提取

把显式的 (-pi^a) 因子除去后，有限层得到

\[
G_p(a):=-\pi^{-a}\tau_p(\bar\omega^{-a})
=\Gamma_p\left(\frac{a}{p-1}\right).
\]

若能把有限角色 (a) 嵌入权空间中的局部解析参数 (s)，则其对数导数会给出

\[
\frac{d}{ds}\log \Gamma_p(s).
\]

Diamond 的 (p)-进 Euler 常数采用的规范是

\[
\gamma_p=-\frac{\Gamma_p'(1)}{\Gamma_p(1)},
\]

所以在 (s=1) 附近，归一化 Gauss--Dwork 系数的对数导数正是一个 (gamma_p) 型候选。这个规范及其与 (p)-进 log-gamma 的关系见 Diamond 的工作概述，[相关资料](https://www.mdpi.com/2297-8747/24/2/53)。

## 关键的离散—连续缺口

公式本身只给出有限个离散参数

\[
\frac{a}{p-1},qquad 0\leq a\leq p-2.
\]

从相邻 (a) 的差商不能自动得到 (s=1) 的 (p)-进导数。要合法求导，必须同时构造：

1. 一个定义在权空间上的过收敛 Dwork 或 (F)-crystal 族。
2. 与角色 (a) 的特殊化相容的比较同构。
3. 在 (s=1) 处的解析延拓，以及方形减三角快速下降链的同一正则化。

第三项尤其重要。有限域 Gauss 和只看到了有限的 Fourier 层，尚未包含复积分中 (t=\infty) 端产生的 (-\log t) 权。因而目前只能严格写出

\[
\text{finite Dwork Fourier coefficient}
\Longrightarrow
\Gamma_p\text{ special value},
\]

还不能写成

\[
M(\gamma)\text{ 的扩张坐标}
=-\Gamma_p'(1)/\Gamma_p(1).
\]

## 对原目标的推进

这条路线把局部比较的第一步变成了明确的可计算问题：构造归一化 Gauss--Dwork 系数的权空间解析族，并证明其导数等于 filtered-φ 坐标 (u_p) 的局部部分。完成后，Bharadwaj 关于 (gamma_p(a,F)-gamma_p(b,F)) 的超越性结果才可能进入同一个扩张对象。
