# 只移动一个节点时的局部取值

令 \(p\ge5,\ h=(p-1)/2\)，取 \(p\mid B\)。对节点集 \(S_t=\{1,\ldots,h,1+pt\}\)，\(t\ge1\) 为整数，记 \(L_a\) 为在平方节点 \(a^2\) 插值到零的权重。考虑[正节点插值](gamma_fredholm_odd_zh.md)
\[
 P(B,t)=\prod_{a\in S_t}\left(\frac{\Gamma(1-a/B)}{\Gamma(1+a/B)}\right)^{BL_a/(2a)}
\]
及其模型对数 \(X(B,t)\)。实端要求 \(1+pt<B\)。局部端只按有理系数线性组合定义。

则 \(X(B,t)/p\) 延拓为 \(\mathbb Z_p\) 到自身的等距双射。更确切地，有 \(H\in\mathbb Z_p\langle t\rangle\) 满足
\[
 X(B,t)=\log_p B-p(1+t/2)+p^2H(t).
\]
例如两个额外节点 \(1+p\) 与 \(1+2p\) 产生的局部值相差 \(p/2\bmod p^2\)（前者减后者）。这无需对小底数的费马商作任何猜测。

## 插值商

用[费马商计算](gamma_fredholm_centered_fermat_zh.md)中的 \(P(X)=1-X^h,\ U(X),R(X)\)，令 \(y=(1+pt)^2\)，在移动节点上定义 \(r(y)=\log_p(1+pt)-P(y)\)。对限制幂级数逐系数有
\[
 r(y)=p^2(t+t^2/2)+p^3t\,H_1(t),\qquad
 U(y)=pt(-1+pH_2(t)),\qquad R(y)\in p^3t\mathbb Z_p\langle t\rangle .
\]
第一式展开 \(\log(1+pt)-1+(1+pt)^{p-1}\)，第二式用 \(2U'(1)\equiv-1\bmod p\)，第三式用 \(R(1)=0\)。故插值多项式在零点为
\[
 I(0)=P(0)+R(0)+U(0)\frac{r(y)-R(y)}{U(y)}
 =1+p(1+t/2)+O(p^2)
\]
且余项除以 \(p^2\) 为整系数限制幂级数。这里的可去奇点使 \(t=0\) 也有定义。

Bernoulli 余项用[逆幂和](gamma_fredholm_centered_second_zh.md)计算。第 \(j\) 个逆幂和是 \(1,1/2^2,\ldots,1/h^2,1/y\) 的完全齐次对称多项式，属于 \(\mathbb Z_p\langle t\rangle\)。因 \(B^{2j}B_{2j}/(2j(2j-1))\) 的赋值至少为 2 且趋于无穷，余项整体属于 \(p^2\mathbb Z_p\langle t\rangle\)。代入 \(1+\log_p B-I(0)\) 减去该余项即得主式。除以 \(p\) 后为单位斜率的仿射函数加 \(p\) 倍的 1-Lipschitz 函数，故等距，且在每个有限商上是双射。

## 同一分母与整数指数

对固定 \(p\) 及 \(k\ge1\)，先取 \(1\le t\le p^k\) 的全部节点集，再选 \(B\) 为 \(p\) 和所有 \(L_a/(2a)\) 的分母的共同倍数。可以任意放大 \(B\)。所有乘积的指数均为整数，且模型对数在 \(p\mathbb Z_p/p^{k+1}\mathbb Z_p\) 中各出现一次。实端统一有
\[
 |\log P(B,t)-\gamma|\ll_{p,k} B^{-(p+1)}
\]
由节点数为 \(h+1\) 的插值余项得到。故固定插值阶、共同分母、共同实极限和这个量级的误差，仍允许任意多位的局部变化。
