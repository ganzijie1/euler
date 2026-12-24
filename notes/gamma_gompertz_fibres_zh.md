# 矩形行列式约分量对有理候选的一致控制

取 \(d=n-1\ge1,\ m\ge0\)，令 \(N\) 为不小于 \(3d+1\) 的最小奇数，\(w=2d+N+3,\ L=\operatorname{lcm}(1,\ldots,m+d+w)\)。对 \(c=a/b\) 取既约表示，\(b>0\)。置
\[
 M(c)_{ij}=L(bp_{m+i+j}-a q_{m+i+j}),\quad
 0\le i<n,\quad0\le j<w .
\]
令 \(g(c)\) 为所有满阶子式的正最大公因数。则
\[
 \frac1{2^n}\le\frac{g(c)}{g(0)}\le(2b)^n .
\]
更准确地，\(g(c)\mid(2b)^ng(0),\quad g(0)\mid 2^ng(c)\)。特别地，候选值 \(c\) 改变时，所有与 \(2b\) 互素的素数上的公因子完全相同。

## 最大不变量的改进

在[矩形矩阵证明](gamma_gompertz_rectangle_zh.md)中，令 \(\ell\) 取值为 \(L(bp_j-aq_j)\) 的相应平移。则积分恒等式右边多一个 \(b\)。使用 \(P^3t^i,\ 0\le i<N\) 和 \(P^3t^{i+1},\ 0\le i<N\) 两组测试，多出的列保证次数足够。补零把 \(P^3\) 系数列扩至长度 \(N\)。于是最大 Smith 不变量同时整除
\[
 2Lb(N(N+m+1)-2),\quad 2Lb(N(N+m+2)-2).
\]
两个括号的最大公因数为 \(\gcd(N,2)=1\)，故上界改成 \(2Lb\)。

## 两个行格

置 \(\Lambda_c=\{v\in\mathbb Q^n:v^t M(c)\in\mathbb Z^w\}\)。则 \([\Lambda_c:\mathbb Z^n]=g(c)\)，且 \(2Lb\Lambda_c\subset\mathbb Z^n\)。写 \(Q=(q_{m+i+j})\) 为整数矩阵。由 \(M(c)=bM(0)-LaQ\)，有
\[
 2\Lambda_0\subset\Lambda_c,\qquad 2b\Lambda_c\subset\Lambda_0 .
\]
比较余体积即得结论。

