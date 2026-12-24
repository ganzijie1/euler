# 在同一有理伸缩组合中提取欧拉常数

设 \(F(x)=\psi(1+x)+\gamma\)。对每个充分大的 \(n\)，存在分母和总变差为多项式大小的整数权重 \(\beta_r\)，支撑在 \(0<r\le n^{-2}\)。令
\[
 V(x)=F(x)-\sum_r\beta_r F(rx).
\]
则 \(V\) 属于[交集中的公共子域](gamma_quadrature_direction_zh.md)，而且有
\[
 V(x)-F(x)=O_n(x^{n+1})\quad(x\to0),\qquad V(x)=O_n(x^{-n-1})\quad(x\to+\infty).
\]
它满足两项绝对收敛的积分恒等式
\[
 \int_0^\infty V(x)\frac{dx}x=(\log2)^2,\qquad
 \int_0^\infty V(x)\log x\frac{dx}x=-\gamma(\log2)^2.
\]

## 权重

对[双向矩构造](gamma_quadrature_twosided_zh.md)的 \(\mu\) 使用乘法卷积，记 \(1=\delta_1\)，\(\mu^\vee\) 为取倒数的推前。取正有理 \(c\le1\) 足够小，使 \(2c\max(r/r')\le n^{-2}\)，其中 \(r,r'\) 取遍 \(\mu\) 的支撑。可取分母为多项式大小的 \(c\)。置
\[
 A=\mu*\mu^\vee*(2\delta_c-\delta_{c^2}),\qquad
 \beta=1-(1-\mu)^{*2}-A*(\delta_2+\delta_{1/2}-2\delta_1).
\]
首两项相减得到 \(2\mu-\mu*\mu\)，故支撑满足要求。记 \(\widehat\lambda(s)=\sum\lambda_r r^{-s}\)，它将卷积变成乘法。对整数 \(1\le h\le n\)，\(\widehat A(\pm h)=0\)，故 \(\widehat\beta(h)=1,\widehat\beta(-h)=0\)。又 \(\widehat\mu(s)=1+O(s^2)\)，\(\widehat A(s)=1+O(s^2)\)，因此
\[
 1-\widehat\beta(s)=s^2(\log2)^2+O(s^4).
\]
特别地 \(\beta\) 质量为 1，对数矩为零。由 \(F\) 在原点的 Taylor 展开和在正无穷的渐近展开 \(F(x)\sim\log x+\gamma+1/(2x)-\sum_{k\ge1} B_{2k}/(2kx^{2k})\)，所述两端估计成立。

## Mellin 变换

对 \(-1<\Re s<0\)，用 \(F(x)=\sum_{k\ge1} x/(k(k+x))\) 逐项积分，绝对收敛给出
\[
 \int_0^\infty x^{s-1}V(x)\,dx=
 (1-\widehat\beta(s))\frac{-\pi\zeta(1-s)}{\sin\pi s}.
\]
左侧在 \(-1<\Re s<n+1\) 解析。右侧第二个因子在零点为 \(s^{-2}-\gamma s^{-1}+O(1)\)。代入权重的展开，比较常数和一次项即得两式。

若 \(\gamma=a/b\)，这给出对每个 \(n\) 精确成立的关系 \(\int V(x)(b\log x+a)\,dx/x=0\)。线性组合虽已在被积函数中消去显式的欧拉常数，它的积分仍需独立的非零性论证。

## 强制多次变号

把 \(A\) 中的 \(\mu*\mu^\vee\) 换为 \((\mu*\mu^\vee)^{*2}\)，视支撑重新缩小 \(c\)。则 \(1-\widehat\beta(s)\) 在 \(s=1,\ldots,n\) 均至少二阶消失，因为 \((1-\widehat\mu)^2\) 和 \(\widehat A\) 都有这个性质。前面的积分值不变。由于正整数处的 \(-\pi\zeta(1-s)/\sin\pi s\) 至多有一阶极点，得到
\[
 \int_0^\infty x^j V(x)\,dx=0\qquad (0\le j<n).
\]
因此 \(V\) 至少变号 \(n\) 次。否则取全部变号点为根的首一多项式，次数小于 \(n\)，与 \(V\) 相乘同号且不恒为零，积分不可能消失。
