# 固定分母时相邻阶中的第二位变化

设 \(p\ge11\) 为素数，\(h=(p-1)/2\)，取 \(k_0=\min(h,\lceil\sqrt p\rceil+2)\)，取正整数 \(B\) 为 \(D_{h+k_0}\) 的倍数，且 \(p\Vert B\)。记 \(X_m=X_{m,p}(B)\) 为[局部模型对数](gamma_fredholm_centered_second_zh.md)。则
\[
 X_{h+1},\ldots,X_{h+k_0}
\]
都属于 \(p\mathbb Z_p\)，但不全相等模 \(p^2\)。特别地至少一个赋值恰为 1。若 \(Q_p(3)=(3^{p-1}-1)/p\not\equiv0\bmod p\)，前两项就不同。

## 在平方节点上插值

写 \(Q_p(j)=(j^{p-1}-1)/p\)，\(g(j^2)=\log_p j\) 对 \(1\le j<p\) 成立。令 \(I_m\) 是 \(g\) 在前 \(m\) 个平方节点上的次数小于 \(m\) 的插值多项式。由 Lagrange 公式，\(I_m(0)=\sum_{j=1}^m 2jw_{m,j}\log_p j\)。[逆幂和估计](gamma_fredholm_centered_second_zh.md)给出
\[
 X_m\equiv1+\log_p B-I_m(0)\pmod {p^2}.
\]

减去 \(P(X)=1-X^h\)，余项 \(r(j^2)=g(j^2)-P(j^2)\) 满足
\[
 r(j^2)\equiv p^2\left(-Q_p(j)+\tfrac12Q_p(j)^2\right)\pmod {p^3}.
\]
这是将 \(\log_p j=\log_p(1+pQ_p(j))/(p-1)\) 展开所得。设 \(R\) 为余项在前 \(h\) 个点上的插值，所有系数均被 \(p^2\) 整除，因为这些点模 \(p\) 两两不同。置 \(U(X)=\prod_{i=1}^h(X-i^2)\equiv X^h-1\bmod p\)。

对 \(1\le j\le h\)，令 \(y_j=(p-j)^2\)。则
\[
 U(y_j)/p\equiv-2j\,h/j^2\equiv1/j,\qquad
 Q_p(p-j)\equiv Q_p(j)+1/j\pmod p .
\]
又 \(R(y_j)\equiv R(j^2)=r(j^2)\bmod p^3\)。故
\[
 \frac{r(y_j)-R(y_j)}{pU(y_j)}
 \equiv F(j):=Q_p(j)-1+\frac1{2j}\pmod p .
\]

## 从二次剩余回到零点

对 \(1\le k\le h\) 有 \(I_{h+k}=P+R+pU V_k\)，其中 \(V_k\) 在 \(y_h,\ldots,y_{h-k+1}\) 上插值上式左边，次数小于 \(k\)，系数均为 \(p\) 进整数。由于 \(U(0)\equiv-1\)，
\[
 X_{h+k}\equiv \log_p B+pV_k(0)\pmod{p^2}.
\]
各步 Newton 基在零点为单位。因此前 \(k\) 个局部对数相同模 \(p^2\)，等价于 \(F(h),\ldots,F(h-k+1)\) 全相同模 \(p\)。

取 \(j=(p-r)/2\)，其中 \(1\le r\le p-2\) 为奇数。由费马商乘法律和二项式展开，
\[
 Q_p((p-r)/2)\equiv Q_p(r)+1/r-Q_p(2),
 \quad F((p-r)/2)-F(h)\equiv Q_p(r)\pmod p .
\]
因此须找一个小奇数 \(r\)，满足 \(Q_p(r)\ne0\bmod p\)。

取最靠近 \(\sqrt p\) 的奇整数 \(a\)，取不超过 \(2p/a\) 的最大奇数 \(b\)，令 \(c=2p-ab\)。则 \(a,b,c\) 均为正奇数，\(c<2a\)，并且 \(b\le 2p/(\sqrt p-1)<2\sqrt p+3\)。对 \(p\ge 13\) 有 \(a,b,c<p\)，对 \(p=11\) 直接取 \(3,7,1\)。若三者费马商全零，则 \(Q_p(ab)\equiv Q_p(c)\equiv0\)。但 \(ab=2p-c\) 给出 \(Q_p(ab)-Q_p(c)\equiv2/c\ne0\)，矛盾。所取奇数对应的 \(k=(r+1)/2\le k_0\)，即证。
