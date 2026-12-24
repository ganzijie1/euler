# 从二阶积分到整数子空间判据

尚未证明欧拉常数 \(\gamma\) 无理。这组研究笔记给出了一个与无理性等价的整数表示问题。以下推导未经独立审稿，也没有核定首创性。

## 一条可直接检验的命题

设 \(J=2^l\)，\(H_j=\sum_{i=1}^j1/i\)。问是否存在固定 \(0<c<C\) 和 \(K>0\)，使无穷多个 \(l\) 有整数权重 \(b_j\)（\(cJ\le j\le CJ\)）满足
\[
 \max |b_j|\le KJ,\qquad 1\le\left|\sum b_j\right|\le J^2/l,
\]
\[
 \prod [j(j+1)]^{b_j}=2^t,\quad 1\le |t|\le l,\qquad
 \sum b_j\left(6H_j-\frac1{j(j+1)}\right)\in\mathbb Z .
\]
肯定回答等价于 \(\gamma\) 无理。验证某个有限窗口只涉及整数和有理数。两个方向的难度不同，已有推导在从无理性构造权重时使用了无理性本身。

## 证明链

1. [二阶平移积分](gamma_sondow_tailcriterion_zh.md)给出 \(I_j=6\gamma+3\log(j(j+1))-6H_j+1/(j(j+1))\)，且 \(0<I_j\le j^{-4}\)。因此最大系数 \(h\) 控制到最近整数的距离 \(d=\|6B\gamma+3t\log2\|\ll h/J^3\)，其中 \(B=\sum b_j\)。
2. [显式窗口构造](gamma_sondow_explicitwindow_zh.md)用三个位置的权重实现乘积，用两种尺度把有理项调到接近整数。五阶差分可精确修正剩下的有理误差。
3. [Simpson 求积](gamma_sondow_simpson_zh.md)与[样条分类](gamma_sondow_spline_zh.md)解释一次系数修正的四类例外。[换尺度](gamma_sondow_linearrepair_zh.md)把例外中心 \(n\) 变为 \(n/2\) 或 \(3n/2\)，直到例外消失。所需 16 个模板有[整数矩阵复核](verify_gamma_sondow_linearrepair.py)。
4. [交替区间](gamma_sondow_masscapacity_zh.md)在保持乘积是二幂时实现很大的权重和。结合[一次窗口](gamma_sondow_linearwindow_zh.md)，给定上述 \(B,t\) 时，最小最大系数满足
\[
 J^3d\ll h_{\min}\ll J+J^3d.
\]
5. 若 \(\gamma\) 无理，在适当的收敛分母尺度，同时改变 \(B,t\) 可由抽屉原理得 \(d\le J^{-2}\)，详见[对数长度的指数区间](gamma_sondow_logwindow_zh.md)。若 \(\gamma\) 有理，设 \(6v\gamma\in\mathbb Z\)，则 \(d\ge\|3vt\log2\|/v\)。

## 哪些部分使用了 OpenAI 的工作

[整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)允许无穷位的系数属于曲线周期域。这里 \(\log2=\int_1^2 dx/x\) 属于该域。对固定正整数 \(v\)，得到 \(\|3vt\log2\|\ge |t|^{-1-o(1)}\)。这使有理假设下的最小高度达到 \(J^3/l^{1+o(1)}\)，而无条件可达到 \(J^3/l^{1-o(1)}\)。固定素数二的有限位也可加入，见[二进系数判据](gamma_sondow_openaiwindow_zh.md)。

仅要区分一次与接近三次的高度，初等的有限无理性指数已经足够。取
\[
 L_m=\int_0^1\frac{[x(1-x)]^m}{(1+x)^{m+1}}\,dx,\qquad
 D_m=\operatorname{lcm}(1,\ldots,m).
\]
换元 \(y=1+x\)，展开 \(((y-1)(2-y))^m/y^{m+1}\)。负次幂 \(y^{-1-i}\) 的系数被 \(2^i\) 整除，故 \(D_mL_m=A_m\log2-B_m\)，\(A_m,B_m\) 为整数且大小至多指数增长。又 \(L_m\le(3-2\sqrt2)^m\)，在 \([1/4,1/2]\) 上积分给出指数下界。由 \(D_m=e^{m+o(m)}\)，取 \(m=\lceil K\log q\rceil\)，\(K\) 足够大，使 \(0<qD_mL_m<1/2\)。若 \(a\) 为离 \(q\log2\) 最近的整数，则
\[
 |A_m|\cdot|q\log2-a|\ge\|qD_mL_m\|=qD_mL_m\ge q^{-O(1)}.
\]
因此 \(\|3vt\log2\|\gg_v l^{-O(1)}\) 已可初等取得。精确到对数幂一的估计则使用了上述外部定理。

## 有限验证与尚缺的一步

[巨大窗口推论](gamma_sondow_giantwindow_zh.md)由既有的千万位分母检验推出一个明确尺度的二次高度证书。它和上述需无穷多个窗口的一次界有区别。

目前没有独立证明无限多次出现 \(|t|\ge1\) 的小误差组合。如果直接应用抽屉原理，可能每次都只得到 \(t=0\)。要真正证明无理性，需绕过这一退化，或通过其他途径获得不依赖无理性假设的短权重。
