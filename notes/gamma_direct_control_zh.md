# 有理函数的直接构造与高度下界

固定实数 \(\lambda\)，整数 \(U,d,L,T\ge1\) 及有限素数集 \(S\)，记 \(M=\prod_{p\in S}p\)。存在正半轴上为正的有理函数 \(J\in\mathbb Q(u)\)，使
\[
 J(u)-1=O(u^{d+1}),\qquad
 \sup_{1\le u\le U}|\log J(u)-\lambda u|\le e^{-T},
 \qquad J(\mathbb Q_p)\subset 1+p^L\mathbb Z_p\ (p\in S).
\]
可取次数 \(O_\lambda(U+T+d)\)，整系数分子分母的最大系数位数
\[
 O_\lambda\big(N\log(2N)+L\log(2M)\big),\qquad N=U+T+d.
\]

先选次数 \(n=O_\lambda(U+T)\) 的整系数多项式 \(P\) 与正整数 \(Q\)，使 \(P/Q\) 在 \([1,U]\) 上逼近 \(e^{\lambda u}\)，绝对误差至多 \(\varepsilon=e^{-T-|\lambda|U}/8\)，并在整个正半轴为正。具体地，取 \(e^{\lambda u/2}\) 的 Taylor 多项式到 \(k=\lceil C_\lambda(U+T)\rceil\) 阶，将每个系数舍入到分母 \(D=\lceil(2U)^{3k}\rceil\) 的格点上，记结果为 \(A/D\)。取 \(P=A^2+1,\ Q=D^2\)。由余项上界 \(e^{|\lambda|U/2}(e|\lambda|U/(2k))^{k+1}\) 和舍入误差 \((k+1)U^k/D\)，取充分大 \(C_\lambda\) 即可。这里 \(n=2k\) 作为次数上界。

由中国剩余定理选 \(1\le c\le M\) 使 \(g(u)=u^2+cu+1\) 在每个模 \(p\) 下无根。对 2 取奇数，对奇素数令 \(c^2-4\) 为二次非剩余。这样的剩余类存在，因为方程 \(y^2=c^2-4\) 等价于 \((c-y)(c+y)=4\)，只有 \(p-1\) 个解对。令 \(h=\lceil(n+d+1)/2\rceil\)，取 \(B\) 为严格大于 \((U^{2h}+M U^h+1)/\varepsilon\) 的最小正 \(M^L\) 倍数，定义
\[
 J(u)=\frac{g(u^h)+B u^{d+1}P(u)}{g(u^h)+B u^{d+1}Q}.
\]
显然零点条件和系数界成立。在实区间，\(J/(P/Q)\) 是两个 \(1+[0,\varepsilon]\) 中的数之商，因为 \(P,Q\ge1\)。其对数绝对值至多 \(\varepsilon\)。对 \(P/Q\) 使用相对误差界即得结论。

对 \(p\in S\)，有 \(v_p(g(u^h))=2h\min(0,v_p(u))\)，故对任意次数不超过 \(2h\) 的整系数多项式 \(H\)，\(H(u)/g(u^h)\) 在整个 \(\mathbb Q_p\) 上取整值。将分子分母同除以 \(g(u^h)\) 即得同余。

## 必要的算术代价

若 \(J(1)=a/b\ne1\) 既约，局部条件强制 \(M^L\mid a-b\)，所以
\(\log\max(|a|,|b|)\ge L\log M-\log2\)。
当 \(\lambda\ne0\) 且 \(T\) 充分大时该条件自动满足。若 \(L\log M\ge N\log(2N)\)，上述构造的位数界与这条必要界同阶。此处允许一般有理函数，[乘积构造](gamma_moving_control_zh.md)另给出特定因式分解。

