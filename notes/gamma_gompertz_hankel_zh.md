# Gompertz 常数的矩阵逼近

令 \(Q_j,P_j,G\) 取[实与素数处的联合逼近](gamma_gompertz_congruence_zh.md)中的记号。置
\[
 A_n=(P_{i+j})_{0\le i,j<n},\quad B_n=(Q_{i+j})_{0\le i,j<n},
 \qquad \lambda_n=\max_{v\ne0}\frac{v^{\mathsf T}A_nv}{v^{\mathsf T}B_nv}.
\]
则
\[
 G-\lambda_n=\exp(-(8+o(1))\sqrt n).
\]
这里用的是广义特征值，不能直接当作有理逼近。

## 两个正积分

逐项积分并用二项式卷积，或对 \(u<1\) 比较指数生成函数，得
\[
 Q_j=\int_0^\infty x^j e^{-x}e^{-1}I_0(2\sqrt x)\,dx,\quad
 R_j=Q_jG-P_j=\int_0^\infty x^j e^{-x}2K_0(2\sqrt x)\,dx .
\]
第二式由 \(2K_0(2\sqrt x)=\int_0^\infty e^{-t-x/t}dt/t\) 先对 \(x\) 积分得到。因此 \(G-\lambda_n\) 是次数小于 \(n\) 的非零多项式 \(P\) 对两个正权的平方积分比的最小值。两权之比 \(r(x)=2eK_0(2\sqrt x)/I_0(2\sqrt x)\) 严格递减，且 \(\log r(x)=-4\sqrt x+O(1)\) 当 \(x\to\infty\)。

## 右端尾部

记 \(d\mu=e^{-x}dx\)。用标准 Laguerre 多项式 \(L_j\) 作为正交归一基，乘 \(x\) 的三项递推系数为 \(-j,2j+1,-(j+1)\)。故 \(P\) 次数小于 \(n\) 时
\[
 \|x^l P\|_{L^2(\mu)}\le(4(n+l)+2)^l\|P\|_{L^2(\mu)}.
\]
这由三条对角线分别估计算子范数后迭代得到。

固定 \(0<\epsilon<1\)，取 \(b=4+\epsilon,\ l=\lfloor\epsilon n/16\rfloor\)。归一化 \(\|P\|_{L^2(\mu)}=1\)。在 \(bn\le x\le100n\) 上，含 \(I_0\) 的积分至多
\(e^{20\sqrt n}((4(n+l)+2)/(bn))^{2l}\)，指数小。为处理 \(x>100n\)，直接用 \(L_j(x)=\sum_{i=0}^j\binom ji(-x)^i/i!\)，有
\(|L_j(x)|\le\exp(2\sqrt{jx})\)，故 \(|P(x)|^2\le n\exp(4\sqrt{nx})\)。乘上 \(e^{-x+2\sqrt x}\) 后尾部仍指数小。分母至少 \(1/e\)，从而比值下界为 \((1-o(1))r(bn)\)。
## 逼近右端点的多项式

取 \(l=\lfloor n^{3/4}\rfloor,\ j=n-1-l,\ P(x)=x^l L_j(x)\)。固定 \(0<\epsilon<1\)，记 \(a=4-\epsilon,\ b=4-\epsilon/2\)。则 \(L_j(x)^2d\mu\) 在 \([bn,\infty)\) 上的质量有正下界。事实上对每个固定正整数 \(r\)，由三项递推
\[
 \int (x/n)^r L_j(x)^2d\mu\to [t^0](2-t-t^{-1})^r=\binom{2r}r.
\]
因为有限步内所有下标都是 \(n+o(n)\)。选 \(r\) 使 \(\binom{2r}r>b^r\)，用 \(2r\) 次矩和 Cauchy 不等式得到所述下界。

因此分母至少为 \(c_\epsilon(bn)^{2l}\)。由于 \(x^2K_0(2\sqrt x)\) 有界，分子在 \(x\le an\) 的贡献不超过 \(O((an)^{2l-2})\)。除以分母后为 \(\exp(-\Omega_\epsilon(n^{3/4}))\)。其余部分的比值不超过 \(r(an)\)。与前节夹逼，令 \(\epsilon\downarrow0\)，得到指数 8。

## 给定有理数的检验

对 \(X_q=e(\operatorname{Ein}(1)-q)\)，上述最大广义特征值满足
\[
 X_q-\lambda_n=e(\gamma-q)+\exp(-(8+o(1))\sqrt n).
\]
故有理性等价于某个固定 \(q\in\mathbb Q\) 使这个差趋零。指数 8 估计的是特征值的实误差，还没有给出足以与其比较的算术下界。
