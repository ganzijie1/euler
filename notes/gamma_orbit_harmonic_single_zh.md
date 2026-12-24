# 单点误差与调和数分母

取固定基素数，权重 \(k_i\) 为任意正整数，允许随 \(m\) 变化。用[正测度](gamma_orbit_harmonic_window_zh.md)所定义的 \(f\)，设
\[
 Q(T)=A(T^2),\quad n=\deg Q=2d,\quad
 P=[Q\widehat f]_{\ge0},\qquad Q\widehat f-P=O(T^{-2l-1})
\]
其中 \(0\le l\le d\)，且 \(Q\) 为整数值多项式。假设 \(A(-x)\) 在 \(x>0\) 恰有 \(l\) 个变号点。固定 \(\eta>0\)，若 \(2l\ge\eta n\)，则对 \(m\ge1\)
\[
 |Q(m)f(m)-P(m)|\ge\exp(-C_\eta\sqrt m).
\]
常数只依赖基素数和 \(\eta\)。当 \(l=d\) 时，变号点的条件自动成立。

## 正性

令 \(R\) 为以这些变号点为单根的 \(l\) 次首一多项式。多项式除法给出
\[
 E=Q(m)f(m)-P(m)=\int_0^\infty\frac{A(-x)}{m^2+x}\,d\mu(x),
\qquad \int x^jA(-x)\,d\mu(x)=0\quad(0\le j<l).
\]
如果变号点少于 \(l\)，以对应的乘积测试就与正交矛盾。对恰好 \(l\) 个变号点的情形，因 \((R(x)-R(-m^2))/(x+m^2)\) 次数小于 \(l\)，得到
\[
 |E|=\frac{1}{|R(-m^2)|}\int_0^\infty\frac{|A(-x)R(x)|}{m^2+x}\,d\mu(x).
\]

## 定量估计

在 \(x=n^2y,\ 1\le y\le2\) 上密度至少为 \(e^{-O(n)}\)，与正权重无关。记 \(a=[T^n]Q\)，各变号点为 \(\rho_j\)。则
\[
 \int_1^2|A(-n^2y)R(n^2y)|\,dy
 \ge e^{-O(n)}|a|n^n\prod_{j=1}^l(n^2+\rho_j).
\]
事实上对任意复数 \(z\)，\(\int_1^2\log|y-z|dy\ge\log(1+|z|)-O(1)\)，这由大模情形的三角不等式和有界情形下对数奇点可积得到。对全部根逐项相加再用 Jensen 不等式即得。于是
\[
 |E|\ge e^{-O(n)}|a|n^n(1+m/n)^{-2l-2}.
\]
由[仅要求分母取整数值时的留数界](gamma_orbit_harmonic_sharp_zh.md)有 \(|a|n^n\ge\exp(2l\log n-O(n))\)。故
\[
 \log |E|\ge 2l\log\frac{n^2}{n+m}-O(n)-2\log(1+m).
\]
若 \(n\le m\)，用 \(2l\ge\eta n\) 将 \(O(n)\) 吸收进对数内的固定因子。负部至多为 \(n\max(0,\log(Cm/n^2))=O_\eta(\sqrt m)\)。若 \(n>m\)，则 \(\log(n^2/(n+m))\ge\log(n/2)\)，同样得到下界。这里取 \(n\ge2\)，常数多项式可由积分直接处理。

## 对欧拉常数的含义

取 \(m=\prod p_i^{k_i}\)，记 \(D(m)=H_m-\sum_i k_i(H_m-H_{m/p_i})\)，则
\[
 f(m)=\gamma-D(m)+\frac{1+\sum_i(p_i-1)k_i}{2m}.
\]
置 \(D_*=D(m)-(1+\sum_i(p_i-1)k_i)/(2m)\)。若 \(Q(m)\ne0\)，令 \(v\) 是 \(Q(m)D_*+P(m)\) 的既约正分母。则对充分大的 \(m\) 有
\[
 v|E|\ge 1 .
\]
事实上只需讨论 \(|E|<1\)。误差下界中 \(2l\ge\eta n\) 迫使 \(n=O_\eta(\sqrt m)\)。前面以对数积分估计 \(A(-n^2y)\) 时可以保留所有根的 \(1+|z|\) 因子，因而
\[
 |E|\ge e^{-O(n)}|Q(m)|(1+m/n)^{-n-2l-2}.
\]
这给出 \(\log |Q(m)|=O_\eta(\sqrt m\log m)\)。由 \(n!Q\) 整系数与 Bernoulli 数分母公式，\(P(m)\) 的分母整除 \(n!\operatorname{lcm}(1,\ldots,n+1)^2\)。故对 \(m/2<p<m\) 的素数，\(P(m)\) 在 \(p\) 处整，而 \(D_*\) 的分母含 \(p\)，因为只有 \(H_m\) 含 \(1/p\)，且其系数 \(1-\sum k_i\) 的绝对值介于 1 和 \(p-1\) 之间。因此除去整除 \(Q(m)\) 的素数外，这些 \(p\) 全部整除 \(v\)。得 \(\log v\ge(1/2-o(1))m\)，结合单点下界即得结论。

这允许先合并有理项再清分母。若进一步将整数线性形式的两个整数系数同时除以公因子，所得形式可能更小，以上结论没有控制该步。
