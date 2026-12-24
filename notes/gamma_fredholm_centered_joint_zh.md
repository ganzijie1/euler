# 同时指定局部对数与分圆权重

取充分大的整数 \(n\)。对 \(5\le p\le 2n\)，任给 \(\xi_p,\eta_p\in\mathbb Z_p\)，记 \(h_p=\lfloor\log_p(2n)\rfloor\)。存在整数指数的对称 Gamma 乘积 \(Y\)，满足
\[
 X_p(Y)\equiv\xi_p,\qquad Z_p(Y)\equiv\eta_p\pmod{p^{h_p}},
 \qquad \log|\log Y-\gamma|=-4n^2+o(n^2).
\]
误差符号可任选，分母与全部指数绝对值之和均在 \(\exp(O(n))\) 以内。这里 \(X_p\) 是[指定表达式的模型对数](gamma_fredholm_centered_five_zh.md)，\(Z_p\) 是[分圆权重差](gamma_fredholm_centered_weight_zh.md)。这两个量只按给定公式计算。

## 产生两个独立的方向

先固定 \(p\)。在 \(n\le m\le3n\) 中选取 \(m\)，使不超过 \(2m\) 的最大 \(p\) 幂 \(Q\) 满足 \(m\bmod Q>Q/2\)。具体地，令 \(q=p^{h_p},\ n=aq+b\)。若 \(2b>q\)，取 \(m=n\)。否则若 \(2a+1<p\)，取 \(m=aq+(q+1)/2\)，此时 \(a\ge1,\ 2m<pq\)。余下 \(2a+1=p\) 时取 \(m=pq-1\)，此时 \(Q=pq\)，且 \(m\le3n\) 因为 \(p\ge5\)。

用[五乘积构造](gamma_fredholm_centered_five_zh.md)中的 \(R_n,R_{2n}\)，至少一个记为 \(R\)，有 \(X_p(R)\equiv1\bmod p\)。再令
\[
 S_m=P_m(2D_m)/P_m(D_m).
\]
由[缩放公式](gamma_fredholm_centered_scale_zh.md)有 \(X_p(S_m)\equiv0\bmod p\)，由权重公式得
\[
 Z_p(S_m)\equiv \frac{D_m/Q}{2\lfloor m/Q\rfloor+1}\not\equiv0\bmod p.
\]
条件 \(D_m/Q>m\) 对充分大的 \(n\) 一致成立，因为 \(Q\le2m\)。故两列 \((X_p,Z_p)\) 在模 \(p^{h_p}\) 上形成可逆矩阵。

## 同时合并

以 \(P_{3n}(D_{3n})\) 为初始项，用 \(R_n,R_{2n}\) 以及全部选中的 \(S_m\) 为修正项。在每个素数处只用刚选出的两列解相应的线性方程组，其他修正指数取零模 \(p^{h_p}\)。再逐列用中国剩余定理取代表，令 \(L=\prod_{5\le p\le 2n}p^{h_p}\)，各修正指数可取在 \([0,L)\) 中。所有修正项对数的绝对值均至多为 \(|\log R_n|(1+o(1))\)，因为[余项界](gamma_fredholm_centered_zh.md)中的 \(D_m\) 单调，固定分母时主界的相邻比值至多为 \((3n+1)^2/D_n^2\)，在此范围趋于零。

最后额外乘 \(R_n^{\pm 10nL}\)，全部同余保留，误差由这一项决定。因 \(L\mid D_n\)，所述大小界和两侧精度都成立。

这组构造表明，即使额外指定这些分圆权重的有限精度，仍可自由改变模型对数的局部极限。它没有给出所有分圆作用下整个权重函数相同的两组表达式。
