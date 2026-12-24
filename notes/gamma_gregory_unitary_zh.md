# Gregory 测度的等距变换

置 \(A(x)=-\log(1-x)/x\)。用[正测度密度](gamma_gregory_moment_zh.md) \(g\)，对多项式定义
\[
 TP(x)=\int_0^1\frac{xP(x)-tP(t)}{x-t}\,dt.
\]
则 \(T(x^k)=\sum_{j=0}^k x^{k-j}/(j+1)\)。由[行列式的生成函数恒等式](gamma_gregory_hankel_zh.md)，
\[
 \int TP\,TQ\,g\,dx=\int xPQ\,dx.
\]
以下积分均在 \([0,1]\) 上。三角换基可逆且多项式稠密，所以 \(T\) 延伸为从 \(L^2(x\,dx)\) 到 \(L^2(g\,dx)\) 的满等距。因 \(T1=1\)，有 \(\int TP\,g\,dx=\int xP\,dx\)。直接相减亦得
\[
 T(xP)=x TP+\int tP(t)\,dt.
\]

## 欧拉常数所在的向量

令 \(F=T^{-1}A\)。因 \(\int A^2g\,dx<\infty\)，该式有意义。对 \(0<y<1\)，几何级数给出
\[
 T[(1-yx)^{-1}]=A(y)/(1-yx).
\]
用 \(A(x)=\int(1-yx)^{-1}dy\) 得
\[
 F(x)=\int\frac{y}{-\log(1-y)}\frac{dy}{1-yx},
 \qquad
 \gamma=\int A g\,dx=\int x F(x)\,dx .
\]
交换可先在 \(y\le1-\epsilon\) 截断，再用模平方支配收敛和等距性。于是
\[
 [x^k]F(x)=\mu_k=\int_0^1\frac{(1-t)^{k+1}}{-\log t}\,dt
 =\sum_{j=1}^{k+1}(-1)^{j+1}\binom{k+1}j\log(j+1).
\]
最后一步用 \(\int_0^1(1-t^j)/(-\log t)\,dt=\log(j+1)\)。得到 \(\gamma=\sum_{k\ge0}\mu_k/(k+2)\)。这一步把 Gregory 系数的阶乘分母换成了对数线性式。

## 从任意远的系数中提取 \(\log 2\)

令
\[
 D_m(y)=\frac{(y(2-y))^m-y^m}{y(1-y)}
 =y^{m-1}\sum_{l=0}^{m-1}(2-y)^l .
\]
则 \(\sum_{k=m-1}^{2m-2}[y^k]D_m(y)\,\mu_k=\log2\)。事实上代 \(y=1-e^{-x}\) 后左边为
\[
 \int_0^\infty \big((1-e^{-2x})^m-(1-e^{-x})^m\big)\frac{dx}x .
\]
截断并伸缩即得。系数绝对值和为 \((3^m-1)/2\)。

## 倍增限制

原常数写作 \(\gamma=\int_0^\infty K(x)\,dx/x\)，其中 \(K(x)=x/(e^x-1)-e^{-x}\)。记 \(D_m\) 所对应的核为 \(J_m(x)\)。对任何有限线性组合 \(J=\sum a_mJ_m\)，都有
\[
 \sum_{j\in\mathbb Z} J(2^jx)=\sum a_m
\]
对全部 \(x>0\) 成立。相反，\(P(x)=\sum_{j\in\mathbb Z}K(2^j x)\) 在右半平面全纯且不恒定。级数两端分别用零点一阶消失与指数衰减保证紧集上的正规收敛。令 \(x=\epsilon+2\pi i\)，则 \(j\ge0\) 的每个虚部均严格为正，首项的虚部趋于无穷。负指标之和保持有界，因其各项在极限点无极点且远尾为几何级数。故 \(P\) 在实区间 \([1,2]\) 上也不能是常数。

由三角不等式
\[
 \int_0^\infty |K-J|\frac{dx}x
 \ge \inf_{c\in\mathbb R}\int_1^2|P(x)-c|\frac{dx}x>0.
\]
故这一族即使允许任意实系数，也不能使绝对值积分误差趋于零。带符号误差仍可能很小。
