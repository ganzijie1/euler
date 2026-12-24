# 倍增插值的分母与误差指数

沿用[倍增配对](gamma_cm_pair_zh.md)。令 \(m=\lfloor\alpha n\rfloor,\ 0<\alpha\le1\)，\(D\) 为各权重的最小公分母，\(Q=\operatorname{lcm}_{1\le r\le m}(4^r-1)\)。那么
\[
 \log D=\log Q+O(n^2/\log n)=\frac{3\log4}{\pi^2}m^2+O(n^2/\log n).
\]

## 分母

把矩条件乘以 \(D\)，因 \(x_j\) 的分母只含不超过 \(2n\) 的素数，\(Q\) 的大于 \(2n\) 的素数部分必整除 \(D\)。对每个素数，\(Q\) 中其最高幂不超过 \(4^m\)。用素数计数上界，全部不超过 \(4n\) 的素数部分的对数为 \(O(n^2/\log n)\)。

上界从 Lagrange 基看更直接。令 \(k_j=n+j\)，则
\[
 l_j(X)=\prod_{i\ne j}\frac{k_j^2(k_i^2X-n^2)}{n^2(k_i^2-k_j^2)}.
\]
所有系数的公分母整除 \(n^{2m}m!(4n)!\)，因为差的乘积为带符号的 \(j!(m-j)!\)，和的乘积由不同的正整数构成。再应用 \(L\) 只需乘 \(Q\)，故 \(\log D\le\log Q+O(n\log n)\)。

对每个奇素数 \(p\)，令 \(d=\operatorname{ord}_p(4)\)。由提升指数公式，\(p\) 在 \(\Phi_r(4)\) 的赋值只在 \(r=d\) 与 \(r=dp^k,\ k\ge1\) 时非零，分别为 \(v_p(4^d-1)\) 与 1。故 \(Q=\prod_{r\le m}\Phi_r(4)\)。由 Möbius 反演 \(\log\Phi_r(4)=\varphi(r)\log4+O(1)\)。把 \(\varphi(r)=r\sum_{d\mid r}\mu(d)/d\) 求和即得所述主项。

## 在调和值中检验大素数

设 \(C(X)=\sum_{r=0}^m c_r X^r\) 为 \(x_j\) 上以 \(h_{k_j}-h_{2k_j}\) 为值的插值多项式。当 \(p>4n\) 且 \(d\le m\)，记 \(a=v_p(4^d-1)\)。各 \(c_r\) 均为 \(p\) 整，且
\[
 (4^d-1)A\equiv-\sum_{s=1}^{\lfloor m/d\rfloor} c_{sd}/s\pmod{p^a}.
\]
这是因为 \((4^{sd}-1)/(4^d-1)\equiv s\bmod p^a\)。故右侧非零模 \(p\) 当且仅当 \(A\) 的既约分母保留该素数的全部幂次。权重公分母的大素数下界不能直接代入 \(A\)。

## 误差的指数

写 \(t=ny\)，则 \(B(u)=y^{2m}/\prod_{j=0}^m((1+j/n)^2+y^2)\)。于是
\[
 \lim_{n\to\infty}-\frac1n\log(\gamma-A)=
 \min_{y>0}\left[2\pi y+\int_1^{1+\alpha}\log(1+s^2/y^2)\,ds\right].
\]
在正的紧区间上由 Riemann 和一致收敛和 \(L(Pq)\) 的上下界可直接夹逼。近零用 \(B\le y^{2m}\)，远端用 \(B\le y^{-2}\) 及指数尾界。目标函数严格凸，唯一极小点满足
\(\pi y=\int_1^{1+\alpha}s^2/(s^2+y^2)\,ds\)。


