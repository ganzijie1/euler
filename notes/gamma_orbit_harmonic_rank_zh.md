# 代入任意整数时的满秩及量化下界

固定互异正有理数 \(u_i\) 和总次数上限 \(b\ge1\)，取 \(h(u_iT)\) 的全部总次数不超过 \(b\) 的单项式为行 \(F=(1,F_1,\ldots,F_s)\)。存在 \(c,C>0\)，使充分大整数 \(n\) 上，对每个非零整数列 \(a\)，有
\[
 \log\|a\|_\infty\le c\,\frac{(\log n)^2}{\log\log n}
 \ \Longrightarrow\
 |F(n)a|\ge\exp\left(-C\frac{(\log n)^2}{\log\log n}\right).
\]

## 约束独立性

令 \(V(D,H)\) 为次数至多 \(D\) 的有理多项式 \(Q\) 构成的空间，要求 \(Q\widehat F_i\) 的 \(T^{-1},\ldots,T^{-H}\) 项全为零。若 \(D\ge C_0(H+1)\)，则
\[
 \dim V(D,H)=D+1-sH .
\]
否则存在不全为零的 \(R_i\) 次数小于 \(H\)，使 \([T^{-1}]Q\sum_i R_i\widehat F_i=0\) 对每个次数不超过 \(D\) 的 \(Q\) 成立。分别取 \(Q=T^j,\ 0\le j\le D\)，再从 \(\sum R_i\widehat F_i\) 中减去其多项式部分，得到非零多项式组合的消失阶至少为 \(D+2\)。这与[线性消失阶上界](gamma_orbit_harmonic_zero_zh.md)矛盾。

## 精确的代入核

取 \(D=\lceil(C_0+s+2)(H+3)\rceil\)。写 \(P_i(Q)=[Q\widehat F_i]_{\ge0}\)。对任意有理数 \(n\)，映射
\[
 Q\mapsto(Q(n),P_1(Q)(n),\ldots,P_s(Q)(n))
\]
在 \(V(D,H)\) 上的核恰为 \((T-n)V(D-1,H+1)\)。因为若所有分量都能被 \(T-n\) 整除，除法使余项再多消失一阶，反向乘回也成立。由维数公式，映射的秩正是 \(s+1\)。

## 高度与实误差

记 \(L=D+H+2\)。到 \(L\) 阶的全部系数公分母和绝对值均至多 \(\exp(O(L\log L))\)。这由 Bernoulli 系数公式和固定次卷积得到，公分母可由 Bernoulli 数的 Stirling 数表示及 \(L!\) 的固定次幂控制。清分母后取非零的 \(sH\) 阶子式，用 Cramer 公式取整系数基（在有理数上张成即可）。再统一清除各 \(P_i\) 的分母。各行高度至多 \(\exp(O(H^2\log(H+2)))\)。

当 \(L=O(\log n)\)，由 Binet 余项界，各 \(h(u_i n)\) 截至 \(L\) 次的误差至多 \(n^{-L-1}\exp(O(L\log L))\)。有限次乘积截断仍有此界。于是
\[
 |Q(n)F_i(n)-P_i(Q)(n)|\le n^{-H-1}\exp(O(H^2\log(H+2))).
\]
取 \(H=\lfloor\delta\log n/\log\log n\rfloor\)，先取 \(\delta\) 充分小，再取 \(c\) 充分小，右边乘 \((s+1)\|a\|_\infty\) 后小于 \(1/2\)。由满秩至少一行在 \(a\) 上的整数值非零。用 \(|Q(n)|\le n^D\exp(O(H^2\log(H+2)))\) 即得下界。
