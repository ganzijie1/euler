# 调和数项的最高次素数分母由低次系数决定

设 \(P(X)=\sum b_d X^d\) 为次数至多 \(D\) 的整数值奇多项式，\(B=\sum b_dH_d\eta(-d)\)。取奇素数 \(p\)，写
\[
 D=tp+r,\qquad 0\le r<p,\quad 1\le t,\quad t+r<p .
\]
则
\[
 t p^{t+1}B\equiv -p^t\sum_{d\le t+r} b_d\eta(-d)\pmod p .
\]
特别地，要求 \(B\) 在 \(p\) 处整时，右边必须为零。

## 证明

用 \(\mathcal E(X^d)=\eta(-d)\) 表示交错求和泛函。由[有限变换](gamma_cotangent_euler_zh.md)，它在整数系数多项式上只产生二的幂分母，且模 \(p\) 消去 \(X^p-X\) 的所有整系数倍式。

因 \(D<p^2\)，在二项式基中将 \(P\) 乘以 \(p^t\) 再模 \(p\)，只有下标至少 \(tp\) 的项可能留下。每项的分子含有 \(t\) 个完整剩余系，故
\[
 p^tP\equiv (X^p-X)^tT(X),\qquad \deg T\le r.
\]
对 \(X^{pj+t-j}T\)，所有次数的整数商均为 \(j\)，因为 \(t+r<p\)。乘以对应的 \(pH_d\) 模 \(p\) 即乘 \(H_j\)。再用 \(\mathcal E\) 后，各组都给出同一因子 \(\mathcal E(X^tT)\)。故
\[
 p^{t+1}B\equiv \mathcal E(X^tT)
 \sum_{j=0}^t(-1)^{t-j}\binom tj H_j
 =\frac{(-1)^{t-1}}t\mathcal E(X^tT).
\]
末式由对 \(H_j=\int_0^1(1-x^j)/(1-x)\,dx\) 求和得到。低次部分对应 \(j=0\)，其符号为 \((-1)^t\)，即得结论。

## 这一次分母确实可能出现

固定 \(t\)，取充分大的奇素数 \(p\)，令 \(k=tp\) 或 \(tp+1\) 中的奇数。中心二项式
\[
 P(X)=\binom{X+(k-1)/2}{k}
\]
满足 \(T(X)=(p^t/k!)X^{k-tp}\) 模 \(p\)，由对称配对可见。因 \(\eta(-(t+k-tp))\) 是固定的非零有理数，充分大时 \(v_p(B)=-t-1\)。而由 \(D!\) 和调和数的分母界，这是 \(tp\le D<(t+1)p,\ D\ge k\) 下允许的最大分母指数。此例只用于测量整个多项式空间的分母。

[精确核验](../check_gamma_cotangent_bden.py)对奇数 \(k\le301\) 的中心二项式检验 4114 组同余，其中 200 组还满足 \(k-tp\le1\) 且达到分母上界。
