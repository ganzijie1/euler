# 三次多项式权与二进处的检验

取正偶数 \(n\)，令 \(P(x)=[x(1-x)(1-2x)]^n=\sum_{i=n}^{3n}u_ix^i\)，记
\[
 I_h=\int_{[0,1]^2}\frac{(xy)^hP(x)P(y)}
 {(1-xy)(-\log(xy))}\,dx\,dy,\quad
 D_j=\operatorname{lcm}(1,\ldots,j).
\]
考虑 \(0\le h\le r=\lfloor n/3\rfloor,\ M=3n+r\)。由 \(z=4x(1-x)\) 有 \([x(1-x)(1-2x)]^2=z^2(1-z)/16\le1/108\)。剔除两个幂次以保证可积，得
\[
 0<I_h\le I_0\ll108^{-n}.
\]

## 整数矩阵

定义
\[
 C=\sum_i u_i^2,\quad A_h=\sum_i u_i^2 H_{h+i},\quad
 W_j=-2\sum_{i<j\le k}\frac{u_i u_k}{k-i},\qquad
 U_{p,h}=D_{2n}\sum_{j=n+1}^{3n} W_j v_p(h+j).
\]
与 [Sondow 积分](https://arxiv.org/abs/math/0209070)同样地，
\[
 I_h=C\gamma-A_h+D_{2n}^{-1}\sum_{p\le M}U_{p,h}\log p.
\]
具体地，对几何级数的第 \(l-1\) 项将 \(1/(-\log(xy))\) 写成 \(\int_0^\infty(xy)^t dt\)，得到 \(\int_l^\infty(\sum_i u_i/(h+i+t))^2dt\)。对角项给出 \(u_i^2/(l+h+i)\)，非对角项给出 \(2u_i u_k\log((l+h+k)/(l+h+i))/(k-i)\)。将对数拆成相邻差再对 \(l\) 求和，使用 \(\sum W_j=C\)（因 \(P(1)=0\)），得到上式。所有 \(U_{p,h},D_M A_h\) 均为整数。

## 一个充分条件

令 \(c=(c_h)\) 为整数列，\(T=\sum c_hU_{2,h}\)，对 \(T\ne0\) 令 \(T_{\rm odd}=|T|2^{-v_2(T)}\)。若无穷多个偶数 \(n\) 存在
\[
 \sum_h c_h U_{p,h}=0\quad(p\text{ 奇}),\quad T\ne0,\qquad
 \|c\|_1 T_{\rm odd}\le e^{\eta n}
\]
且 \(\eta<\log108-14/3=0.01546\ldots\)，则 \(\gamma\) 无理。一般取 \(r=\lfloor\alpha n\rfloor\) 时阈值是 \(\log108-4-2\alpha\)，例如 \(\alpha=1/6\) 给出 \(0.34879\ldots\)。

若 \(\gamma=u/v\) 为有理数，乘以 \(vD_M\) 后可写成
\[
 |q\log2-b|\ll_v D_M108^{-n}\|c\|_1,\qquad q=v(D_M/D_{2n})T,\quad b\in\mathbb Z.
\]
因此 \(|q|\,|q\log2-b|\,|q|_2|b|_2\) 至多为常数倍
\[
 \frac{D_M^2}{D_{2n}}108^{-n}\|c\|_1 T_{\rm odd}.
\]
素数定理给出指数衰减。由 \(\sum|u_i|\le6^n\)，向量高度至多 \(e^{O(n)}\)，且 \(|q|\to\infty\)。应用[曲线周期子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean)于无穷处的 \(q,q\log2-b\) 和二进坐标型，得到某条有理直线上有无穷多个解，与 \(\log2\) 无理矛盾。

## 尚缺非零性

可以用抽屉原理同时强迫所有奇素数行消失和 \(T\) 被 \(2^{\lfloor Kn\rfloor}\) 整除，\(K\) 为任意固定正数，且 \(\log\|c\|_1=O_K(n/\log n)\)。因为行数 \(O(n/\log n)\)，各系数为 \(e^{O(n)}\)，按整数盒的像数计数即可。但 \(T=0\) 也符合这些条件，甚至可以直接把二进那一行也设为零。还需要排除所有短解都落入这个更小的核。
