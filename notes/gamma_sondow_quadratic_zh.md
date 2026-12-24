# 整数权重和为一时，平移范围的最优数量级

设 \(P=P(n)\) 是不超过 \(n\) 的最大素数，\(n\ge2\)。令 \(M_n\) 为使[固定阶数平移积分](gamma_cm_mixedplateau_zh.md) \(I_{n,s}\) 在 \(0\le s\le M_n-n\) 内能用和为一的整数权重消去全部对数的最小上界。则
\[
 P^2\le M_n\le (2n-1)P
\]
其中下界对 \(n<3P/2\) 成立，故适用于一切充分大的 \(n\)。这把[前一版](gamma_sondow_shiftunit_zh.md)的上界降至二次。下界来自[单位根筛](gamma_sondow_massbarrier_zh.md)。若 \(M<P^2\)，用 \(p=P\) 且取消失阶 \(h=\min(2n,M)\)，则 \(p\mid\binom{2n}n\)。但 \(n<3P/2\) 时对 \(P\ge3\) 没有进位，矛盾。\(P=2\) 时另由直接计算。

[精确整数格检验](verify_gamma_sondow_shiftunit.py)对 \(n=2,\ldots,15\) 求得最小值依次为
\[
4,9,9,25,25,49,49,49,49,121,121,169,169,169.
\]
每次均用 Hermite 标准形的变换矩阵回乘验证。样本中均为 \(P^2\)。对 \(n=1\) 有 \(M_1=1\)。

## 任意权重多项式的整数恒等式

设 \(F(t)\in\mathbb Z[t]\) 本原，次数 \(d\)，\(F(0)F(1)\ne0\)。对任意整数 \(k\ge2\)，存在
\[
 L(t)\in\mathbb Z[t],\qquad L(0)=0,\quad L(1)=1,\quad
 \deg L\le2d+1,\qquad F(t)\mid L(t^k)-L(t).
\]
以下给出局部证明。把 \(L(t^k)-L(t)=F(t)B(t)\) 连同两个取值要求写成有限个整数线性方程，商的次数取至多 \(k(2d+1)-d\)。由 Smith 标准形，只需对每个素数 \(\ell\) 给出 \(\mathbb Z_\ell\) 解。

在 \(\mathbb Q_\ell\) 上考虑根的多重集，由 \(F\) 的根 \(\alpha\)、相应的 \(\alpha^k\) 以及 \(0,1\) 组成。按绝对值等于一和不等于一分两组。各组在 Galois 作用下稳定。第一组取首一根多项式 \(U\)，第二组取本原根多项式 \(V\)，均在 \(\mathbb Z_\ell[t]\) 中。具体地，第二组对小根取 \(t-\beta\)，大根取 \(1-t/\beta\)，再相乘。于是 \(\bar U(0)\ne0\)，\(\bar U\) 首一，\(\bar V\) 是 \(t\) 的幂。

令 \(a=\deg U,\ b=\deg V\)。映射
\[
 (A,B)\longmapsto AU+BV,\qquad \deg A<b,\quad\deg B<a
\]
到次数小于 \(a+b\) 的多项式空间模 \(\ell\) 可逆，因为由核条件得 \(\bar U\mid\bar B\)，故两项都为零。于是可在 \(\mathbb Z_\ell\) 中取 \(AU+BV=1\)，令 \(L=BV\)。它在单位根组上恒等于一，在另一组上恒等于零，均计重数。特别地 \(L(1)=1,L(0)=0\)。由于 \(\alpha\) 和 \(\alpha^k\) 始终同组，所求整除成立，商的整性来自 Gauss 引理。又 \(a+b=2d+2\)，次数符合要求。

## 应用于平移积分

将 \(D(t)=\sum_{j=1}^n W_{n,j}t^{j-1}\) 缩放为本原整数多项式 \(F\)。对每个素数 \(k\le n\) 用上述恒等式，设
\[
 B_k(t)=\frac{L_k(t^k)-L_k(t)}{tF(t)}\in\mathbb Z[t].
\]
则 \(B_k(1)=0\)，且把 \(t^j\) 线性映至 \(\log j\) 时，\(tFB_k\) 恰映至 \(\log k\)。令 \(a_k=\sum_{j=1}^n [t^{j-1}]F\,v_k(j)\)，取
\[
 B(t)=1-\sum_{k\le n,\ k\ {\rm prime}}a_k B_k(t).
\]
于是 \(B(1)=1\)，\(tFB\) 对数全消，次数至多 \(P(2n-1)\)。把 \(F\) 换回 \(D\) 只改变比例。取 \(b_s=[t^s]B\) 即得所求。

此论证给出的是整数解的存在性。组合积分仍为 \(\binom{2n}n\gamma-R\)，有理项的可能分母增长到 \(\operatorname{lcm}(1,\ldots,M_n)\)，未给出足以证明无理性的误差界。
