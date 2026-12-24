# 高阶对数与倒数矩的二次支撑

固定非负整数 \(r\)。存在仅依赖 \(r\) 的常数 \(C_r\)，使每个充分大的 \(d\) 都有支撑在 \(1\le n\le C_rd^2\) 的整数权重，满足
\[
 \sum w_n=1,\qquad \sum w_n n^{-h}=0\ (1\le h\le d),\qquad
 \sum w_n(\log n)^j=0\ (1\le j\le r).
\]
最后的等式甚至在把各素数对数视为独立形式变量时成立。该定理不依赖 Schanuel 命题。

## 对偶

记 \(v(n)=(v_\ell(n))_{\ell\le C_rd^2,\ \ell\ \mathrm{prime}}\)。用全部次数至多 \(r\) 的单项式作为形式矩条件。由 Smith 标准形，只需对每个素数 \(p\) 证明以下结论。若常数项为零的多项式 \(P(X)=\sum_{h=1}^d b_h X^h\) 和总次数至多 \(r\) 的多项式 \(F\) 在 \(\mathbb Q_p\) 上满足
\[
 P(1/n)+F(v(n))\in\mathbb Z_p\quad(1\le n\le C_rd^2),
\]
则 \(F(0)\in\mathbb Z_p\)。我们将证明 \(b_h\in\mathbb Z_p\)，再取 \(n=1\)。

令 \(l=r+1\)。沿 \(n,an,\ldots,a^ln\) 作 \(l\) 阶差分。因 \(v(a^jn)=v(n)+jv(a)\)，得到
\[
 Q_a(1/n)\in\mathbb Z_p,\qquad
 Q_a(X)=\sum_{h=1}^d b_h(a^{-h}-1)^lX^h,\qquad a^l n\le C_rd^2 .
\]

## 小素数

对所有 \(p\le p_0(r)\) 取 \(a=p\)，使 \(C_r\) 足够大，保证 \(n=1,\ldots,4(d+1)^2\) 全可用。由[倒数节点的整系数插值](gamma_inverse_one_zh.md)，\(Q_p\) 的所有系数均为 \(p\) 整，故 \(v_p(b_h)\ge lh\)。

## 大素数的高次项

先固定 \(K\ge 4\)，稍后再取足够大。对 \(p>p_0\) 取 \(a=2\)，令 \(k\ge0\) 为满足 \(p^k\le Kd\) 的最大整数。设 \(C_r\ge 2^{l+2}K\)。在每个 \(1\le j\le k\) 的赋值层，\(Q_2(p^{-j}Y)\) 在 \(Y=1/y\) 处取整，其中 \(1\le y\le4d,\ p\nmid y\)。故[上包络及分层根数证明](gamma_inverse_tensor_sharp_zh.md)逐字给出
\[
 \max_h\{h-v_p([X^h]Q_2)\}\le 2d/p^k<2p/K
\]
当 \(k\ge1,\ Q_2\ne0\) 时成立。令 \(p_0\) 足够大使 \(l\log2/\log p_0<1/2\)，则
\[
 v_p(b_h)\ge h/2-2p/K.
\]
因此所有 \(h\ge4p/K\) 的系数都为整。若 \(k=0\)，则 \(p>Kd\)，无需先消去高次项。

## 用光滑数选择伸缩

由[光滑数计数](gamma_inverse_tensor_dickman_zh.md)，存在常数 \(\eta>0\) 仅依赖 \(l\)，对充分大的 \(x\)，不超过 \(x\) 且素因子不超过 \(x^{1/l}\) 的正整数至少有 \(\eta x\) 个。取 \(K>16/\eta\)，增大 \(p_0\) 使这一估计对 \(x\ge p_0/2\) 成立。

置 \(x=\min(\lfloor p/2\rfloor,\lfloor Kd/2\rfloor)\)。这些光滑数模 \(p\) 互异，均为单位。对 \(k\ge1\) 时尚未处理的 \(h<4p/K\)，以及 \(k=0\) 时全部 \(h\le d\)，它们的数量大于 \(h\)。因此其中有一个并非 \(X^h-1\) 的根。它有某个素因子 \(a\le x^{1/l}\) 满足 \(a^h\not\equiv1\bmod p\)。

对这一 \(a\) 使用 \(Q_a\)。因为 \(a^l\le Kd\)，可用全部 \(1\le n\le 4d,\ p\nmid n\)。舍去已经整的高次项，余下次数小于 \(p-1\) 且不超过 \(d\)。可选足够多个模 \(p\) 互异的单位作 Vandermonde 插值，故其系数都为整。特别地 \(b_h(a^{-h}-1)^l\) 为整，得到 \(b_h\) 为整。对每个 \(h\) 分别选择 \(a\)，即得结论。

## 加入正幂矩

将该解与[正幂对数矩的多项式构造](gamma_inverse_tensor_logpower_zh.md)作乘法卷积。前者的生成函数在原点为 \(1+O(z^{r+1})\)，故不会改变后者所需的任何 Taylor 条件。所得解的支撑至多为
\[
 C_r d^2(s+1)^{2r+1}.
\]
取 \(s+1=p>2r\) 为素数且 \(d=2p^a\)，前文的赋值下界至少为 \(p^{2r+1}d^2/4\)。在形式条件下无条件得到相同量级。在数值条件下，下界对 \(r\ge2\) 采用 Schanuel 命题。
