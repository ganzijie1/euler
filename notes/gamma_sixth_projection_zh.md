# 同时精确消去二次和四次逆幂矩的高度判据

设 \(U(n)=H_n-1/(2n)\)，\(L_k=\operatorname{lcm}(1,\ldots,k)\)。有固定正整数 \(A\) 及绝对常数 \(B\)，使对每个固定的 \(s,a\in\mathbb Z,\ s\ne0\)，下述问题有解。取 \(R\) 充分大，令 \(C_R^{(6)}\) 为整数权重 \(w_n\) 的一范数最小值，要求
\[
 R\le n\le R(\log R)^B,\quad
 \sum w_n=As,\quad
 \sum w_n\log n=\sum w_n/n^2=\sum w_n/n^4=0,\quad
 \sum w_n U(n)=Aa .
\]
则
\[
 R^6|s\gamma-a|\ll C_R^{(6)}
 \ll_s R^6|s\gamma-a|+R(\log R)^B .
\]
指数与常数均未优化。此前的[七因子投影](gamma_seven_projection_zh.md)还要求一次逆幂矩为零，此处使用中点修正后的调和数 \(U\)。

## 六阶分母

令 \(X\) 为大整数，\(r\) 满足 \(2L_Xr\in\mathbb Z\)。有
\[
 \Delta^6 F(n)=1/e_n,\qquad F(n)=1/n,\quad
 e_n=n(n+1)\cdots(n+6)/720 .
\]
这些分母为整数。对 \(X\le n\le 2000X\)，最小公倍数覆盖 \(2L_X\)，因每个 \(k\le X\) 均能取 \(1440k\) 的倍数在此区间。取 \(J=\lceil 12\log X\rceil,\ L=L_J=X^{12+o(1)}\)，分解 \(Lr=\sum c_n/e_n\)。除首项外每项模 \(e_n\) 取最小绝对代表，把整数差移到首项。于是
\[
 \sum |c_n|/L\ll X^7|r|+X^8/L .
\]
再写 \(c_n/L=\sum_{j\le J}z_{nj}/j\)，对 \(j>1\) 可把 \(|z_{nj}|\) 控制在 \(j/2\) 内，\(j=1\) 的系数至多为 \(|c_n/L|+J\)。利用步长 \(j\) 的六阶差分恒等式
\[
 \frac{\Delta^6F(n)}j=
 \sum_{0\le t_1,\ldots,t_6<j}
 \Delta^6 F(jn+t_1+\cdots+t_6)
\]
与[互素网格](gamma_sixth_grid_zh.md)，得到四个齐次约束下 \(U\) 投影为 \(Dr\) 的整数向量，代价
\[
 \ll (X^7|r|+X)(\log X)^{C_1}
\]
且支撑在 \([X/(\log X)^{C_1},X(\log X)^{C_1}]\)。常数 \(D\) 与网格相同。

## 初始向量及误差

令 \(T e_n=e_{2n}\)，\(P(T)=(4T-1)(16T-1)\)，\(c=P(1)=45\)。取 \(u=2^k\in[R,2R)\)，令
\[
 b=sP(T)\{c-[kc+P'(1)](T-1)\}e_u,\qquad
 v=P(T)(T-1)^2e_u.
\]
则总和分别为 \(c^2s,0\)，对数及二次、四次逆幂矩都为零。由
\[
 \log n+\gamma-U(n)=1/(12n^2)-1/(120n^4)+1/(252n^6)+O(n^{-8})
\]
得 \(U(b)=c^2s\gamma+O_s(R^{-6}\log R)\)，而
\[
 U(v)\sim-\frac{P(1/64)(1/64-1)^2}{252u^6}
\]
非零。用 \(v\) 的最近整数倍把 \(U(b)\) 调到距 \(c^2a\) 为 \(O(R^{-6})\)，所用倍数为 \(O_s(R^6|s\gamma-a|+\log R)\)。

取 \(X=\lceil R(\log R)^{C_1+2}\rceil\)，上面剩余误差的分母整除 \(2L_X\)。将已调整的向量乘 \(D\)，再按六阶分母构造补齐误差。取 \(A=c^2D\)，增大固定的 \(B\) 即得上界。下界对任意可行权重直接用同一展开。

故若能对每个固定候选独立证明该最小值在无穷多尺度超过 \(R^{1+\epsilon}\)，其中 \(0<\epsilon<5\)，即可排除有理性。该下界仍未得到。
