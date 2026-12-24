# 实现 \(S=1\) 的平方量级支撑

对 \(N,r\ge1\)，可在 \(M=O(r(N+r))\) 内取整数权重，满足[伸缩取样](gamma_integer_dilation_zh.md)的对数条件和 \(S=1\)。当 \(N=O(r)\) 时，由[素数整除](gamma_dilation_primes_zh.md)及 Bertrand 定理，所需的最小 \(M\) 为 \(\Theta(r^2)\)。此处没有控制 \(A\) 或权重大小。

沿用[有限支撑反证](gamma_dilation_finite_zh.md)。若失败，则有取值于 \(\mathbb Q_p/\mathbb Z_p\) 的完全加性函数 \(f\)，在 \([N,M]\) 上满足 \(P(E)f(n)=1/p\)。取 \(L=\lfloor\log_p r\rfloor,\ D=L+2\)，并按[外部根消去](gamma_dilation_outer_zh.md)定义 \(P_0,B_\lambda,R_d\)。

## 直接消去外部根

对于每组 \(|\alpha|_p=p^\lambda>1\)，取 \(2\le d\le D\) 使 \(R_d\) 没有这个绝对值的根。在包含 \(\alpha\) 的有限扩域中令 \(X=\alpha Y\)。此时 \(B_\lambda(\alpha Y)\) 的常数项和首项都是单位，所有系数都是整的。取 \(R_d(\alpha Y)\) 的最大绝对值系数 \(c\)，有 \(|c|_p\ge1\)，因为 \(R_d\) 的 Gauss 范数为 1。多项式 \(R_d(\alpha Y)/c\) 的约化为单项式，这从其所有根的绝对值都不为 1 可见。

两者的约化互素，在模 \(B_\lambda(\alpha Y)\) 的有限自由整环模上，后者的乘法矩阵行列式是单位。求逆再长除，得到等于 1 的整系数 Bézout 组合。取乘子次数分别严格小于另一多项式的次数。代入 \(Y=X/\alpha\) 并将 \(1/c\) 并入乘子后，系数仍整。由次数受限的 Bézout 组合的唯一性，系数在 \(\mathbb Z_p\) 内。

将这些组合相乘，再乘 \(P_0\)，可得 \(P_0\) 本身是 \(P\) 和各 \(R_d\) 的整系数组合，次数至多 \((2L+1)(r-1)\)。故
\[
 P_0(E)f(n)=\text{常数}\quad
 (N\le n\le B=\lfloor M/D\rfloor-(2L+2)r).
\]

## 缩短检测递推所需的区间

令 \(p^k\) 为 \(n\le B\) 上 \(f(n)\) 的最大阶。因原递推常数非零，\(k\ge1\)。令 \(g=p^{k-1}f\)，在此区间视作模 \(p\) 函数。分两种情形取
\[
 J=\begin{cases}r+1,&L\le1,\\
 \lfloor\sqrt r\rfloor+2,& L\ge2 .
 \end{cases}
\]
只要 \(B\ge 4J(N+4r)\)，原来的[双向递推论证](gamma_dilation_finite_zh.md)给出双向序列 \(G\)，在 \([N+r,B-r]\) 等于 \(g\)，且对 \(1\le d\le J\) 有
\[
 g(d)=0,\qquad G(dn)=G(n)\quad(n\in\mathbb Z).
\]
其中齐次递推由 \((X-1)P_0(X)\) 模 \(p\) 去掉零根得到。因 \(P_0\) 首一，若 \(G\) 为常数，则利用 2 的幂可推出整个区间上的 \(g\) 为零，再由首一递推向右补齐剩余下标，得到矛盾。

当 \(L\le1\) 时，连续 \(r+1\) 项相等已迫使 \(G\) 为常数。当 \(L\ge2\) 时，\(p\le\sqrt r\)，故 \(G(pn)=G(n)\)。双向可逆有限域递推的序列是周期序列。若周期为 \(p^a t\)，则 \(G(n+t)=G(p^a(n+t))=G(p^a n)=G(n)\)。所以可取素于 \(p\) 的周期。最小递推多项式整除 \(X^t-1\)，没有重根。

取 \(s=\lfloor r/p^L\rfloor<p\)，由分母最高的 \(p\) 次幂对应的那些项，模 \(p\) 有
\[
 P(X)\equiv u(1-X)^{p^L-1}
 \left(\sum_{j=1}^{s}(1-X)^{j-1}/j\right)^{p^L},
 \qquad u\ne0.
\]
因各外部因子的约化为常数，\((X-1)P_0(X)\) 模 \(p\) 至多有 \(s\) 个不同根。故 \(G\) 的最小递推阶数至多 \(s\)，前 \(J\) 项相同已足够。

最后 \(DJ=O(r)\)，且 \(D(L+1)=O(r)\)，所以取统一的 \(M=O(r(N+r))\) 足够。
